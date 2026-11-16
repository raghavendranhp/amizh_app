import argparse
from uuid import UUID, uuid4

from sqlalchemy import text
from sqlalchemy.orm import Session

from .audit import record
from .auth import provider_request
from .db import engine
from .roles import Role
from .services import find_subject, locked_admins
from .users import ProfileUpdate, User


def main() -> None:
    parser = argparse.ArgumentParser(description="Bind the initial Super Admin to a verified identity.")
    parser.add_argument("subject", type=UUID)
    parser.add_argument("display_name")
    args = parser.parse_args()
    profile = ProfileUpdate(display_name=args.display_name)
    provider = provider_request("GET", f"admin/users/{args.subject}")
    if not provider.is_success:
        raise SystemExit("Provider identity could not be verified.")
    identity = provider.json()
    if identity.get("id") != str(args.subject) or not identity.get("email_confirmed_at"):
        raise SystemExit("A verified provider identity is required.")
    with Session(engine()) as session, session.begin():
        session.execute(text("SELECT pg_advisory_xact_lock(72601001)"))
        admins = locked_admins(session)
        existing = find_subject(session, args.subject)
        if existing is not None and existing.role == Role.SUPER_ADMIN and existing.active:
            return
        if admins or existing is not None:
            raise SystemExit("Bootstrap requires no existing Super Admin and an unmapped identity.")
        user = User(auth_subject=args.subject, display_name=profile.display_name, role=Role.SUPER_ADMIN)
        session.add(user)
        session.flush()
        record(session, "SUPER_ADMIN_BOOTSTRAPPED", None, user.id, uuid4(),
               {"role": Role.SUPER_ADMIN})


if __name__ == "__main__":
    main()

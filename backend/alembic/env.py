from alembic import context

from app import audit, users
from app.config import settings
from app.db import Base, engine

assert audit.AuditEntry.metadata is users.User.metadata is Base.metadata
if context.is_offline_mode():
    context.configure(url=settings().database_url.get_secret_value(),
                      target_metadata=Base.metadata, literal_binds=True)
    with context.begin_transaction():
        context.run_migrations()
else:
    with engine().connect() as connection:
        context.configure(connection=connection, target_metadata=Base.metadata)
        with context.begin_transaction():
            context.run_migrations()

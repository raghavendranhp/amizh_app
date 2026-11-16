import Link from "next/link";
import {notFound} from "next/navigation";
import {AuthCard, Field, Notice} from "../../components/identity";
import {Button} from "../../components/ui/button";

const titles = {
  "sign-in":"Sign in",
  register:"Create a student account",
  "forgot-password":"Forgot password",
  "reset-password":"Set a new password",
  verify:"Verify your email",
} as const;

export default async function IdentityPage({params,searchParams}:{params:Promise<{screen:string}>;searchParams:Promise<Record<string,string|string[]|undefined>>}) {
  const {screen} = await params;
  if (!Object.hasOwn(titles,screen)) notFound();
  const flow=screen as keyof typeof titles;
  const query=await searchParams;
  const token=typeof query.token_hash==="string"?query.token_hash:"";
  const type=typeof query.type==="string"?query.type:"";
  const reset=flow==="reset-password";
  const verify=flow==="verify";
  const isForgot=flow==="forgot-password";
  const hasPassword=!verify&&!isForgot;
  const action=reset?"reset":isForgot?"recover":flow;
  const message=query.status==="recovery"?"If the address has an account, a recovery link will arrive shortly."
    :query.status==="password-updated"?"Password updated. Sign in with your new password."
    :query.status==="unavailable"?"The sign-in service is unavailable. Try again shortly."
    :query.status==="invalid"?"The details or verification link could not be accepted. Check them and try again."
    :undefined;
  const mayVerify=token.length>0&&["signup","email","invite","recovery"].includes(type);
  return <AuthCard title={titles[flow]}>
    <Notice message={message} error={query.status==="invalid"||query.status==="unavailable"}/>
    {verify&&!mayVerify?<p className="lead">Check your inbox for the verification link, then return to sign in.</p>:
    <form className="stack" method="post" action={"/session/"+action}>
      {verify?<><input type="hidden" name="token_hash" value={token}/><input type="hidden" name="type" value={type}/><p className="lead">Continue to confirm this request.</p></>:null}
      {!verify&&!reset&&<Field name="email" label="Email address" type="email" max={254} autoComplete="email"/>}
      {hasPassword&&<Field name="password" label={reset?"New password":"Password"} type="password" min={flow==="sign-in"?undefined:12} max={72} autoComplete={flow==="sign-in"?"current-password":"new-password"}/>}
      {reset&&<Field name="confirm_password" label="Confirm new password" type="password" min={12} max={72} autoComplete="new-password"/>}
      <Button>{verify?"Confirm request":isForgot?"Send reset link":reset?"Update password":titles[flow]}</Button>
    </form>}
    <nav className="nav" aria-label="Account links">
      {flow!=="sign-in"&&<Link href="/sign-in" className="text-link">Sign in</Link>}
      {flow==="sign-in"&&<><Link href="/register" className="text-link">Student registration</Link><Link href="/forgot-password" className="text-link">Forgot password?</Link></>}
    </nav>
  </AuthCard>;
}

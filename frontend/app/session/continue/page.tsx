import {AuthCard} from "../../../components/identity";
import {Button} from "../../../components/ui/button";
import {safeDestination} from "../../../lib/identity-rules.mjs";
export default async function Continue({searchParams}:{searchParams:Promise<{next?:string}>}){
  const {next}=await searchParams;
  return <AuthCard title="Continue your session"><p className="lead">Refresh your session to continue securely.</p><form action="/session/refresh" method="post"><input type="hidden" name="next" value={safeDestination(next)??""}/><Button>Continue</Button></form></AuthCard>;
}

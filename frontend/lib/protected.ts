import {cookies} from "next/headers";
import {notFound, redirect} from "next/navigation";
import {getIdentity, sessionCookies, storedAccess} from "./server-session";
import type {Role} from "../components/identity";

export async function requireUser(path:string, role?:Role) {
  const token=await storedAccess();
  const user=token?await getIdentity(token):null;
  if(!user){
    if((await cookies()).has(sessionCookies.refresh)) redirect("/session/continue?next="+encodeURIComponent(path));
    redirect("/sign-in");
  }
  if(role&&user.role!==role) notFound();
  return {user,token:token!};
}

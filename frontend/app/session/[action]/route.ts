import {cookies} from "next/headers";
import {NextRequest, NextResponse} from "next/server";
import {allowedOrigin, safeDestination, validateCredentials} from "../../../lib/identity-rules.mjs";
import {applicationOrigin, clearSession, getIdentity, provider, readProviderSession, savePasswordSession, saveSession, sessionCookies, storedAccess} from "../../../lib/server-session";
import {rolePaths} from "../../../components/identity";

const screens:Record<string,string>={"sign-in":"/sign-in",register:"/register",recover:"/forgot-password",reset:"/reset-password",verify:"/verify",refresh:"/sign-in",logout:"/sign-in"};

export async function POST(request:NextRequest,{params}:{params:Promise<{action:string}>}) {
  const {action}=await params;
  if(!Object.hasOwn(screens,action)) return new NextResponse(null,{status:404});
  try {
    const origin=applicationOrigin();
    if(!allowedOrigin(request.headers.get("origin"),origin)) return new NextResponse("Request origin rejected.",{status:403});
    const go=(path:string)=>NextResponse.redirect(new URL(path,origin),{status:303,headers:{"Cache-Control":"no-store","Referrer-Policy":"no-referrer"}});
    const fail=()=>go(screens[action]+"?status=invalid");
    if(action==="logout"){
      const response=go("/sign-in");
      const token=await storedAccess();
      const refresh=(await cookies()).get(sessionCookies.refresh)?.value;
      try {
        const revoked=token?await provider("logout?scope=local",{},token):null;
        if(!revoked?.ok&&refresh){
          const refreshed=await provider("token?grant_type=refresh_token",{refresh_token:refresh});
          const session=refreshed.ok?readProviderSession(await refreshed.json()):null;
          if(session)await provider("logout?scope=local",{},session.access_token);
        }
      } catch {
        // Clear local cookies even when the provider cannot be reached.
      }
      clearSession(response);
      return response;
    }
    const form=await request.formData();
    const stored=await cookies();
    if(action==="verify"){
      const hash=form.get("token_hash"),type=form.get("type");
      if(typeof hash!=="string"||!/^[A-Za-z0-9_-]{16,256}$/.test(hash)||typeof type!=="string"||!["signup","email","invite","recovery"].includes(type)) return fail();
      const confirmation=await provider("verify",{token_hash:hash,type});
      if(!confirmation.ok) return fail();
      const session=readProviderSession(await confirmation.json());
      if(!session) return fail();
      const user=await getIdentity(session.access_token);
      if(!user) return fail();
      if(type==="recovery"||type==="invite"){
        const response=go("/reset-password");
        clearSession(response);
        savePasswordSession(response,session);
        return response;
      }
      const response=go(rolePaths[user.role]);
      saveSession(response,session);
      return response;
    }
    if(action==="refresh"){
      const refresh=stored.get(sessionCookies.refresh)?.value;
      if(!refresh) return fail();
      const refreshed=await provider("token?grant_type=refresh_token",{refresh_token:refresh});
      const session=refreshed.ok?readProviderSession(await refreshed.json()):null;
      const user=session?await getIdentity(session.access_token):null;
      if(!session||!user){const response=fail();clearSession(response);return response;}
      const next=form.get("next");
      const response=go(typeof next==="string"?safeDestination(next)??rolePaths[user.role]:rolePaths[user.role]);
      saveSession(response,session);
      return response;
    }
    const fields=validateCredentials(form,action);
    if(!fields) return fail();
    if(action==="register"||action==="recover"){
      const redirectTo=encodeURIComponent(origin+"/verify");
      const result=await provider((action==="register"?"signup":"recover")+"?redirect_to="+redirectTo,
        action==="register"?{email:fields.email,password:fields.password}:{email:fields.email});
      if(result.status>=500||result.status===429) return go(screens[action]+"?status=unavailable");
      return go(action==="register"?"/verify":"/forgot-password?status=recovery");
    }
    if(action==="reset"){
      const token=stored.get(sessionCookies.password)?.value;
      if(!token||!await getIdentity(token)) return fail();
      const result=await provider("user",{password:fields.password},token,"PUT");
      if(!result.ok) return fail();
      await provider("logout?scope=global",{},token).catch(()=>undefined);
      const response=go("/sign-in?status=password-updated");
      clearSession(response);
      return response;
    }
    const signedIn=await provider("token?grant_type=password",fields);
    if(!signedIn.ok) return fail();
    const session=readProviderSession(await signedIn.json());
    const user=session?await getIdentity(session.access_token):null;
    if(!user||!session) return fail();
    const response=go(rolePaths[user.role]);
    saveSession(response,session);
    return response;
  } catch {
    try {return NextResponse.redirect(new URL(screens[action]+"?status=unavailable",applicationOrigin()),303);}
    catch {return new NextResponse("Identity service unavailable.",{status:503});}
  }
}

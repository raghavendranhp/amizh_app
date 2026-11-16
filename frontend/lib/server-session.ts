import {cookies} from "next/headers";
import {NextResponse} from "next/server";
import type {User} from "../components/identity";

export const sessionCookies={access:"amizh_access",refresh:"amizh_refresh",password:"amizh_password"};
const cookieOptions={httpOnly:true,secure:process.env.NODE_ENV==="production",sameSite:"lax" as const,path:"/"};

export type ProviderSession={access_token:string;refresh_token:string;expires_in:number};

export function readProviderSession(value:unknown):ProviderSession|null {
  if (!value || typeof value!=="object") return null;
  const session=value as Partial<ProviderSession>;
  if(typeof session.access_token!=="string"||typeof session.refresh_token!=="string"||
    typeof session.expires_in!=="number"||!Number.isFinite(session.expires_in)||session.expires_in<=0) return null;
  return {access_token:session.access_token,refresh_token:session.refresh_token,expires_in:session.expires_in};
}

function required(name:string):string {
  const value=process.env[name];
  if(!value) throw new Error("Identity service configuration is missing");
  return value;
}

export function applicationOrigin():string {
  return new URL(required("APP_ORIGIN")).origin;
}

export async function provider(path:string, payload:Record<string,string>, token?:string, method="POST") {
  const key=required("SUPABASE_PUBLISHABLE_KEY");
  return fetch(required("SUPABASE_URL").replace(/\/+$/,"")+"/auth/v1/"+path,{
    method, cache:"no-store", signal:AbortSignal.timeout(8000),
    headers:{apikey:key, "Content-Type":"application/json", ...(token?{Authorization:"Bearer "+token}:{})},
    body:JSON.stringify(payload),
  });
}

export async function api(path:string,token:string,method="GET",body?:unknown) {
  return fetch(required("API_BASE_URL").replace(/\/+$/,"")+"/api/v1"+path,{
    method,cache:"no-store",signal:AbortSignal.timeout(8000),
    headers:{Authorization:"Bearer "+token,...(body?{"Content-Type":"application/json"}:{})},
    body:body?JSON.stringify(body):undefined,
  });
}

export async function getIdentity(token:string):Promise<User|null> {
  const response=await api("/auth/me",token);
  if(response.status===401||response.status===403) return null;
  if(!response.ok) throw new Error("Identity service unavailable");
  return response.json() as Promise<User>;
}

export async function storedAccess():Promise<string|undefined> {
  return (await cookies()).get(sessionCookies.access)?.value;
}

export function saveSession(response:NextResponse,session:ProviderSession) {
  response.cookies.set(sessionCookies.password,"",{...cookieOptions,maxAge:0});
  response.cookies.set(sessionCookies.access,session.access_token,{...cookieOptions,maxAge:Math.min(3600,Math.floor(session.expires_in))});
  response.cookies.set(sessionCookies.refresh,session.refresh_token,{...cookieOptions,maxAge:14*86400});
}

export function savePasswordSession(response:NextResponse,session:ProviderSession) {
  response.cookies.set(sessionCookies.password,session.access_token,{...cookieOptions,maxAge:Math.min(600,Math.floor(session.expires_in))});
}

export function clearSession(response:NextResponse) {
  for(const name of Object.values(sessionCookies)) response.cookies.set(name,"",{...cookieOptions,maxAge:0});
}

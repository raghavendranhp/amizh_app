import Link from "next/link";
import {Button} from "./ui/button";
import {paths} from "../lib/identity-rules.mjs";

export type Role = "STUDENT" | "TEACHER" | "SUPER_ADMIN";
export type User = {id:string; display_name:string; role:Role; active:boolean};
export const roleLabels = {STUDENT:"Student", TEACHER:"Teacher", SUPER_ADMIN:"Super Admin"};
export const rolePaths: Record<Role,string> = paths;

export function Brand() {
  return <div><div className="brand">AMIZH Academy</div><p className="motto">IMMERSE. EVOLVE. EXCEL.</p><p className="motto" lang="ta">கல்வியில் அமிழ். மேம்படு. மிளிர்.</p></div>;
}

export function Notice({message,error=false}:{message?:string;error?:boolean}) {
  return message ? <p role={error?"alert":"status"} className={error?"notice error":"notice"}>{message}</p> : null;
}

export function Field({name,label,type="text",value,min,max,autoComplete}:{name:string;label:string;type?:string;value?:string;min?:number;max?:number;autoComplete?:string}) {
  return <div className="field"><label htmlFor={name}>{label}</label><input required id={name} name={name} type={type} defaultValue={value} minLength={min} maxLength={max} autoComplete={autoComplete}/></div>;
}

export function AuthCard({title,children}:{title:string;children:React.ReactNode}) {
  return <><header className="app-header"><div className="wrap"><Brand/></div></header><main className="wrap"><section className="card auth-card stack"><p className="muted">TNPSC test series · <span lang="ta">பொது தமிழ்</span></p><h1>{title}</h1>{children}</section></main></>;
}

export function Portal({user,children}:{user:User;children:React.ReactNode}) {
  return <><header className="app-header"><div className="wrap header-inner"><Brand/><form method="post" action="/session/logout"><Button variant="secondary">Sign out</Button></form></div></header>
  <main className="wrap"><div className="layout"><nav className="card side" aria-label="Account navigation"><Link className="text-link" href={rolePaths[user.role]}>{roleLabels[user.role]} home</Link><Link className="text-link" href="/profile">Profile</Link>{user.role==="SUPER_ADMIN"&&<Link className="text-link" href="/admin/users">Users and staff</Link>}</nav><section className="stack">{children}</section></div></main></>;
}

export function RoleHome({user}:{user:User}) {
  return <section className="card stack"><span className="badge justify-self-start">{roleLabels[user.role]}</span><h1>{roleLabels[user.role]} home</h1><p>Welcome, {user.display_name}.</p><p className="lead">TNPSC Group IV · <span lang="ta">இந்திய வரலாறு</span></p></section>;
}

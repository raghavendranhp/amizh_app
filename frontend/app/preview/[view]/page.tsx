import {notFound} from "next/navigation";
import {ProfilePage, StaffPage} from "../../../components/account-pages";
import {Portal, RoleHome, type User} from "../../../components/identity";
export const dynamic="force-dynamic";
const student:User={id:"student-fixture",display_name:"மீனா",role:"STUDENT",active:true};
const teacher:User={id:"teacher-fixture",display_name:"கார்த்திக்",role:"TEACHER",active:false};
const admin:User={id:"admin-fixture",display_name:"Revathi Raman",role:"SUPER_ADMIN",active:true};
export default async function Preview({params}:{params:Promise<{view:string}>}){
  if(process.env.NODE_ENV!=="development"||process.env.AMIZH_UI_PREVIEW!=="1") notFound();
  const {view}=await params;
  if(view==="staff")return <StaffPage user={admin} items={[admin,student,teacher]} preview/>;
  if(view==="staff-empty")return <StaffPage user={admin} items={[]} preview/>;
  if(view==="staff-error")return <StaffPage user={admin} items={[]} preview error="User accounts could not be loaded."/>;
  if(view==="profile")return <ProfilePage user={student} preview/>;
  const user=view==="student"?student:view==="teacher"?teacher:view==="admin"?admin:null;
  if(!user)notFound();
  return <Portal user={user}><RoleHome user={user}/></Portal>;
}

import {StaffPage} from "../../../components/account-pages";
import type {User} from "../../../components/identity";
import {requireUser} from "../../../lib/protected";
import {api} from "../../../lib/server-session";
export default async function Users({searchParams}:{searchParams:Promise<{cursor?:string}>}){
  const {user,token}=await requireUser("/admin/users","SUPER_ADMIN");
  const {cursor}=await searchParams;
  try{
    const response=await api("/users"+(cursor?"?cursor="+encodeURIComponent(cursor):""),token);
    if(!response.ok) throw new Error("Unable to load user accounts");
    const result=await response.json() as {items:User[];next_cursor:string|null};
    return <StaffPage user={user} items={result.items} nextCursor={result.next_cursor}/>;
  }catch{
    return <StaffPage user={user} items={[]} error="User accounts could not be loaded. Reload to try again."/>;
  }
}

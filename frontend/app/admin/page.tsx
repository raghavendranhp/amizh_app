import {Portal, RoleHome} from "../../components/identity";
import {requireUser} from "../../lib/protected";
export default async function Admin(){
  const {user}=await requireUser("/admin","SUPER_ADMIN");
  return <Portal user={user}><RoleHome user={user}/></Portal>;
}

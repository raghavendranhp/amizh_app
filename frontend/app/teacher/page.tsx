import {Portal, RoleHome} from "../../components/identity";
import {requireUser} from "../../lib/protected";
export default async function Teacher(){
  const {user}=await requireUser("/teacher","TEACHER");
  return <Portal user={user}><RoleHome user={user}/></Portal>;
}

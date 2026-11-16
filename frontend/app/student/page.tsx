import {Portal, RoleHome} from "../../components/identity";
import {requireUser} from "../../lib/protected";
export default async function Student(){
  const {user}=await requireUser("/student","STUDENT");
  return <Portal user={user}><RoleHome user={user}/></Portal>;
}

import {ProfilePage} from "../../components/account-pages";
import {requireUser} from "../../lib/protected";
export default async function Profile(){
  const {user}=await requireUser("/profile");
  return <ProfilePage user={user}/>;
}

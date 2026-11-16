import {Button} from "./ui/button";
import {Field, Notice, Portal, roleLabels} from "./identity";
import type {User} from "./identity";

export function ProfilePage({user,preview=false}:{user:User;preview?:boolean}) {
  return <Portal user={user}><section className="card stack"><h1>Profile</h1><p className="lead">Manage your display name.</p>
    <p><span className="badge">{roleLabels[user.role]}</span></p>
    <form className="stack"><Field name="display_name" label="Display name" value={user.display_name} max={100}/>
      <Button type="button" disabled={!preview}>Save profile</Button>
    </form><Notice message={preview?"Sample profile. Changes are not sent.":"Profile editing is pending the required UI review."}/>
  </section></Portal>;
}

export function StaffPage({user,items,nextCursor,error,preview=false}:{user:User;items:User[];nextCursor?:string|null;error?:string;preview?:boolean}) {
  return <Portal user={user}>
    <section className="card stack"><h1>Users and staff</h1><p className="lead">Manage AMIZH Academy accounts.</p>
      <Notice message={error} error/>
      {!error&&items.length===0&&<Notice message="No accounts found."/>}
      {items.length>0&&<div className="table-wrap" role="region" aria-label="User accounts" tabIndex={0}>
        <table><thead><tr><th scope="col">Name</th><th scope="col">Role</th><th scope="col">Status</th><th scope="col">Action</th></tr></thead><tbody>
          {items.map(account=><tr key={account.id}><td>{account.display_name}</td><td>{roleLabels[account.role]}</td><td><span className="badge">{account.active?"Active":"Inactive"}</span></td>
          <td><details><summary>Account status</summary><Button type="button" variant="secondary" disabled={!preview}>{account.active?"Deactivate":"Reactivate"}</Button></details></td></tr>)}
        </tbody></table>
      </div>}
      {nextCursor&&<Button asChild variant="secondary"><a href={"/admin/users?cursor="+encodeURIComponent(nextCursor)}>Next page</a></Button>}
    </section>
    <section className="card stack"><h2>Invite a teacher</h2><form className="stack"><Field name="display_name" label="Display name" max={100}/><Field name="email" label="Email address" type="email" max={254}/><Button type="button" disabled={!preview}>Invite teacher</Button></form>
      <Notice message={preview?"Sample invitation. No email is sent.":"Account changes are pending the required UI review."}/>
    </section>
  </Portal>;
}

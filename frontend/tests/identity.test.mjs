import {test} from "node:test";
import assert from "node:assert/strict";
import {allowedOrigin, safeDestination, validateCredentials, paths} from "../lib/identity-rules.mjs";

function credentials(email,password,confirm=password){
  const form=new FormData();
  form.set("email",email);
  form.set("password",password);
  form.set("confirm_password",confirm);
  return form;
}
test("accepts only the configured origin for cookie mutations",()=>{
  assert.equal(allowedOrigin("https://academy.example","https://academy.example"),true);
  for(const origin of [null,"null","https://academy.example.attacker.test","https://other.example"]){
    assert.equal(allowedOrigin(origin,"https://academy.example"),false);
  }
});
test("safe return destinations exclude third-party and unintended routes",()=>{
  for(const route of Object.values(paths))assert.equal(safeDestination(route),route);
  for(const route of ["//external.example","https://external.example","/session/logout","/admin/users?x=1"])assert.equal(safeDestination(route),null);
});
test("registration and reset validate passwords without restricting legacy sign-in",()=>{
  assert.equal(validateCredentials(credentials("student@example.com","short"),"register"),null);
  assert.equal(validateCredentials(credentials("invalid","correct-long-password"),"register"),null);
  assert.equal(validateCredentials(credentials("","correct-long-password","wrong"),"reset"),null);
  assert.ok(validateCredentials(credentials("","correct-long-password"),"reset"));
  assert.ok(validateCredentials(credentials("student@example.com","legacy"),"sign-in"));
});

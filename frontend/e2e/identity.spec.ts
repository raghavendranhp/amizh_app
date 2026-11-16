import {expect,test} from "@playwright/test";

test("public entry points and anonymous protected routes",async({page})=>{
  await page.goto("/sign-in");
  await expect(page.getByRole("heading",{name:"Sign in"})).toBeVisible();
  await page.getByRole("link",{name:"Student registration"}).click();
  await expect(page.getByRole("heading",{name:"Create a student account"})).toBeVisible();
  for(const route of ["/student","/teacher","/admin","/profile","/admin/users"]){
    await page.goto(route);
    await expect(page).toHaveURL(/\/sign-in$/);
  }
});
test("mock-first shells and Tamil do not overflow",async({page})=>{
  for(const [view,heading] of [["student","Student home"],["teacher","Teacher home"],["admin","Super Admin home"],["profile","Profile"],["staff","Users and staff"],["staff-empty","Users and staff"],["staff-error","Users and staff"]]){
    await page.goto("/preview/"+view);
    await expect(page.getByRole("heading",{name:heading,exact:true})).toBeVisible();
    await expect(page.getByText("கல்வியில் அமிழ். மேம்படு. மிளிர்.")).toBeVisible();
    expect(await page.evaluate(()=>document.documentElement.scrollWidth)).toBeLessThanOrEqual(page.viewportSize()!.width);
  }
});

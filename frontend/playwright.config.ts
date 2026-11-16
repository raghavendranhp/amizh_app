import {defineConfig} from "@playwright/test";
export default defineConfig({
  testDir:"./e2e",
  use:{baseURL:"http://localhost:3000"},
  webServer:{command:"npm run dev",url:"http://localhost:3000/sign-in",env:{AMIZH_UI_PREVIEW:"1"},reuseExistingServer:false},
  projects:[1440,768,390].map(width=>({name:String(width),use:{viewport:{width,height:900}}})),
});

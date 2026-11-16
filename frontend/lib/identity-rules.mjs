export const paths = { STUDENT: "/student", TEACHER: "/teacher", SUPER_ADMIN: "/admin" };
const destinations = new Set(["/profile","/admin/users", ...Object.values(paths)]);

export function safeDestination(value) {
  return destinations.has(value) ? value : null;
}

export function allowedOrigin(actual, expected) {
  return typeof expected === "string" && expected.length > 0 && actual === expected;
}

export function validateCredentials(form, action) {
  const email = String(form.get("email") ?? "").trim();
  const password = String(form.get("password") ?? "");
  const emailRequired = action !== "reset";
  const passwordRequired = ["sign-in", "register", "reset"].includes(action);
  if (emailRequired && (email.length > 254 || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email))) return null;
  if (passwordRequired && (password.length > 72 || password.length < (action === "sign-in" ? 1 : 12))) return null;
  if (action === "reset" && password !== form.get("confirm_password")) return null;
  return {email,password};
}

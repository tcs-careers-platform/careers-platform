import { chromium } from "playwright";
import { readFileSync } from "node:fs";
import assert from "node:assert/strict";
const accounts = JSON.parse(
  readFileSync(
    ".runtime/" + (process.env.STACK || "demo") + "/.local-accounts.json",
  ),
);
const base = "http://127.0.0.1:" + (process.env.WEB_PORT || 3000);
const b = await chromium.launch({ channel: "chrome" });
const ctx = await b.newContext();
const pages = {},
  errors = [];
try {
  const pub = await ctx.newPage();
  await pub.goto(base);
  await pub.locator(".job").first().waitFor();
  await pub
    .getByLabel("Search jobs", { exact: true })
    .fill("Python roles in Pune or Hyderabad with 3 years of experience");
  await pub.locator(".job").first().waitFor();
  assert.ok((await pub.locator(".job").first().innerText()).includes("Python"));
  await pub.getByRole("link", { name: "Portals", exact: true }).click();
  await pub.locator(".directory a").first().waitFor();
  assert.equal(await pub.locator(".directory a").count(), 7);
  for (const [slug, credentials] of Object.entries(accounts)) {
    if (slug === "candidate2") continue;
    const p = (pages[slug] = await ctx.newPage());
    p.on("pageerror", (e) => errors.push(e.message));
    p.setDefaultTimeout(6000);
    await p.goto(base + "/" + slug);
    await p.waitForURL("**/" + slug + "/login");
    await p.getByLabel("Password", { exact: true }).fill(credentials.password);
    await p.getByRole("button", { name: "Sign in", exact: true }).click();
    await p.locator(".workspace").waitFor();
    assert.equal(p.url(), base + "/" + slug);
    for (const width of [390, 768, 1024, 1440]) {
      await p.setViewportSize({ width, height: 850 });
      assert.ok(
        await p.evaluate(() => document.body.scrollWidth <= innerWidth),
        slug + " overflow " + width,
      );
    }
    console.log(slug, "login and dashboard passed");
  }
  for (const [slug, p] of Object.entries(pages)) {
    await p.reload();
    await p.locator(".workspace").waitFor();
    assert.equal(p.url(), base + "/" + slug);
  }
  const p = pages.candidate;
  await p.getByRole("button", { name: "Career assistant" }).click();
  await p.getByRole("button", { name: "Ask assistant" }).click();
  await p.locator("dialog .item").first().waitFor();
  await p.keyboard.press("Escape");
  await p.getByRole("button", { name: "Account menu" }).click();
  await p.getByRole("button", { name: "Sign out" }).click();
  await p.waitForURL("**/candidate/login");
  await pages.recruiter.reload();
  await pages.recruiter.locator(".workspace").waitFor();
  assert.equal(
    (await ctx.request.get(base + "/api/candidate/state")).status(),
    401,
  );
  assert.deepEqual(errors, []);
  console.log("Independent logout and session persistence passed.");
} finally {
  await b.close();
}

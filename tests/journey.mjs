import { chromium } from "playwright";
import { readFileSync } from "node:fs";
const base = "http://127.0.0.1:" + process.env.WEB_PORT;
const project = process.env.STACK;
if (!project || project === "demo" || process.env.WEB_PORT === "3000")
  throw Error("Run on an isolated test project");
let b;
try {
  b = await chromium.launch({ channel: "chrome" });
  const ctx = await b.newContext({ viewport: { width: 1366, height: 900 } });
  let p;
  const tabs = {};
  ctx.setDefaultTimeout(6500);

  const creds = JSON.parse(
    readFileSync(".runtime/" + project + "/.local-accounts.json"),
  );
  const btn = (name) => p.getByRole("button", { name, exact: true }).first();
  const click = async (name) => {
    await btn(name).click();
  };
  const input = (key, text) =>
    p
      .locator('dialog [name="' + key + '"]')
      .first()
      .fill(text);
  const close = () => click("Close");
  const role = async (name) => {
    const slug = name.toLowerCase();
    p = tabs[slug] ??= await ctx.newPage();
    await p.bringToFront();
    await p.goto(base + "/" + slug);
    await p.locator(".workspace, .loginCard").first().waitFor();
    if (await p.locator(".loginCard").count()) {
      await p
        .getByLabel("Password", { exact: true })
        .fill(creds[slug].password);
      await click("Sign in");
      await p.locator(".workspace").waitFor();
    }
  };
  await role("Candidate");
  await click("Explore jobs");
  const stage = async (key, props = {}) => {
    await click(key);
    for (const [k, v] of Object.entries(props)) await input(k, v);
    await click("Confirm · " + key);
    await p
      .locator("dialog form")
      .getByText("Confirm · " + key, { exact: true })
      .waitFor({ state: "hidden" });
  };
  const app = async (tab, name) => {
    if (tab) await click(tab);
    await p.locator(".item").filter({ hasText: name }).first().click();
  };
  await p.locator(".job").first().waitFor();
  await click("Save Senior Software Engineer");
  await click("Saved jobs");
  await p.locator(".job").first().waitFor();
  await click("Explore jobs");
  await click("Senior Software Engineer");
  await click("Apply now");
  await click("Save draft");
  await p.locator("dialog").waitFor({ state: "hidden" });
  await click("My applications");
  await p.locator(".item").filter({ hasText: "Resume" }).click();
  await click("Review application");
  await p.locator("dialog input[type=checkbox]").check();
  await click("Submit application");
  await p.getByText("Application received", { exact: true }).first().waitFor();
  await close();
  console.log("Application and draft passed");
  await role("Recruiter");
  await app("Pipeline", "Ananya");
  await stage("Send assessment");
  await close();
  await role("Candidate");
  await app("My applications", "Senior Software");
  await stage("Submit assessment", {
    answers: "Built a new API and tested throughput.",
  });
  await close();
  await role("Recruiter");
  await app("Pipeline", "Ananya");
  await stage("Invite to interview");
  await close();
  await role("Candidate");
  await app("My applications", "Senior Software");
  await stage("Book interview");
  await close();
  console.log("Assessment and scheduling passed");
  await role("Interviewer");
  await app(null, "Ananya");
  await stage("Submit feedback", {
    feedback: "Clear example with verifiable test results.",
  });
  await role("Manager");
  await app("Pipeline", "Ananya");
  await stage("Request offer", { reason: "Approved after panel review" });
  await close();
  await role("HR");
  await app("Offers & joining", "Ananya");
  await stage("Submit for approval", { terms: "Example terms in Bengaluru" });
  await close();
  await role("Manager");
  await app("Pipeline", "Ananya");
  await stage("Approve and issue", { reason: "Reviewed" });
  await close();
  await role("Candidate");
  await app("My applications", "Senior Software");
  await click("Accept offer");
  await p.locator("dialog input[type=checkbox]").check();
  await click("Confirm · Accept offer");
  await p
    .locator("dialog")
    .getByText("Offer accepted", { exact: true })
    .first()
    .waitFor();
  await close();
  await role("HR");
  await app("Offers & joining", "Ananya");
  await stage("Confirm verification", { verification: "DEMO" });
  const checklist = async () => {
    await p.locator("dialog .block input[type=checkbox]").first().waitFor();
    for (const el of await p
      .locator("dialog .block input[type=checkbox]")
      .all())
      await el.check();
    await click("Save checklist");
    await p.getByText("Checklist updated").first().waitFor();
    await close();
  };
  await checklist();
  await role("Candidate");
  await app("My applications", "Senior Software");
  await checklist();
  await role("HR");
  await app("Offers & joining", "Ananya");
  await stage("Complete joining");
  await p.getByText(/^EMP-/).waitFor();
  await close();
  console.log("Interview, approval, offer and onboarding passed");
  await role("Recruiter");
  await click("New opening");
  await input("title", "Cloud Developer");
  await input("skills", "Azure");
  await click("Draft from title and skills");
  await p.waitForFunction(
    () => document.querySelector("dialog textarea")?.value.length > 0,
  );
  await click("Request approval");
  await p.locator("dialog").waitFor({ state: "hidden" });
  await role("Manager");
  await p
    .locator(".item")
    .filter({ hasText: "Approval needed" })
    .first()
    .click();
  await click("publish");
  await p.locator("dialog").waitFor({ state: "hidden" });
  console.log("Job approval passed");
  await role("Candidate");
  await p.setViewportSize({ width: 390, height: 844 });
  await click("Menu");
  await click("Hiring drives");
  await click("View drive");
  await click("1. Register");
  await click("2. Apply for drive");
  await click("Review application");
  await p.locator("dialog input[type=checkbox]").check();
  await click("Submit application");
  await p.getByText("Application received", { exact: true }).first().waitFor();
  await stage("Withdraw");
  await close();
  console.log("Mobile drive and withdrawal passed");
} catch (e) {
  let p = b?.contexts()[0].pages()[0];
  if (p) {
    console.log((await p.locator("body").innerText()).slice(-750));
    await p.screenshot({ path: "/tmp/journey-error.png" });
  }
  throw e;
} finally {
  await b?.close();
}

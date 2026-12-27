import { chromium } from "playwright";
const b = await chromium.launch({ channel: "chrome", args: ["--no-sandbox"] });
const p = await b.newPage({ viewport: { width: 1440, height: 1000 } });
p.on("pageerror", (e) => console.log(e.message));
await p.goto("http://127.0.0.1:3000");
await p
  .waitForSelector(".job", { timeout: 18000 })
  .catch(async () =>
    console.log((await p.locator("body").innerText()).slice(0, 500)),
  );
await p.evaluate(() => document.fonts.ready);
for (const width of [1440, 390, 1100]) {
  await p.setViewportSize({ width, height: 970 });
  await p.screenshot({ path: "/tmp/portal" + width + ".png" });
}
await b.close();

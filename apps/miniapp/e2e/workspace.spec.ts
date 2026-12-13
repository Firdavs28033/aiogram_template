import { test, expect } from "@playwright/test";
import { createHmac } from "node:crypto";

test("browser preview cannot mutate data", async ({ page }) => {
  await page.route("https://telegram.org/**", route => route.fulfill({ body: "" }));
  await page.goto("/");
  await expect(page.getByText("You’re viewing a preview.", { exact: false })).toBeVisible();
  await expect(page.getByRole("button", { name: "Add task", exact: true })).toBeDisabled();
  await expect(page.getByRole("heading", { name: "Your tasks" })).toBeVisible();
  await page.screenshot({ path: "test-results/workspace-preview.png", fullPage: true });
});

test("authenticated user creates, completes, reloads and deletes a task", async ({ page }) => {
  const fields: Record<string, string> = {
    auth_date: String(Math.floor(Date.now() / 1000)),
    user: JSON.stringify({ id: 9001, first_name: "Sam", username: "sam" }),
  };
  const secret = createHmac("sha256", "WebAppData").update(process.env.BOT_TOKEN!).digest();
  const check = Object.entries(fields).sort(([a], [b]) => a.localeCompare(b))
    .map(([key, value]) => key + "=" + value).join("\n");
  fields.hash = createHmac("sha256", secret).update(check).digest("hex");
  const initData = new URLSearchParams(fields).toString();
  await page.route("https://telegram.org/**", route => route.fulfill({ body: "" }));
  await page.addInitScript((initData) => {
    (window as any).Telegram = { WebApp: {
      initData, colorScheme: "light", ready() {}, expand() {}, onEvent() {}, offEvent() {},
    } };
  }, initData);
  await page.goto("/");
  await expect(page.getByText("Welcome, Sam.", { exact: false })).toBeVisible();
  const title = "Write a useful template " + Date.now();
  await page.getByLabel("New task").fill(title);
  await page.getByRole("button", { name: "Add task", exact: true }).click();
  await expect(page.getByText(title, { exact: true })).toBeVisible();
  await page.getByRole("checkbox", { name: "Mark " + title + " complete", exact: true }).click();
  await expect(page.getByRole("checkbox", { name: "Mark " + title + " incomplete", exact: true })).toBeChecked();
  await page.reload();
  await expect(page.getByRole("checkbox", { name: "Mark " + title + " incomplete", exact: true })).toBeChecked();
  await page.screenshot({ path: "test-results/workspace-authenticated.png", fullPage: true });
  page.on("dialog", dialog => dialog.accept());
  await page.getByRole("button", { name: "Delete " + title, exact: true }).click();
  await expect(page.getByText(title, { exact: true })).toHaveCount(0);
});

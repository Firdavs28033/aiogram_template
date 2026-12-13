import { defineConfig } from "@playwright/test";
export default defineConfig({
  testDir: "./e2e",
  use: { baseURL: "http://127.0.0.1:5173", viewport: { width: 390, height: 844 } },
  webServer: [
    { command: "python -m uvicorn apps.api.main:app --port 8000 --no-access-log",
      cwd: "../..", url: "http://127.0.0.1:8000/healthz", reuseExistingServer: false },
    { command: "npm run dev", url: "http://127.0.0.1:5173", reuseExistingServer: false },
  ],
});

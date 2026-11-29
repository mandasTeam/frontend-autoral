import { defineConfig } from '@playwright/test';

export default defineConfig({
  testDir: 'checks',
  workers: 1,
  use: { baseURL: 'http://127.0.0.1:4380' },
  webServer: { command: 'npm run dev -- --port 4380', url: 'http://127.0.0.1:4380' },
});

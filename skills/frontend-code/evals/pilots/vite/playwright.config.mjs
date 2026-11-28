import { defineConfig } from '@playwright/test';

export default defineConfig({
  testDir: 'checks',
  workers: 1,
  use: { baseURL: 'http://127.0.0.1:4379' },
  webServer: { command: 'npm run dev -- --port 4379 --strictPort', url: 'http://127.0.0.1:4379' },
});

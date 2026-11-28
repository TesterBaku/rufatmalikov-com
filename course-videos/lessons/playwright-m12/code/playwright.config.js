import { defineConfig } from '@playwright/test';

export default defineConfig({
  testDir: './tests',
  forbidOnly: !!process.env.CI,
  retries: process.env.CI ? 1 : 0,
  workers: 1,
  reporter: [
    ['list'],
    ['html', { open: 'never' }],
    ['junit', { outputFile: 'results.xml' }],
  ],
  use: {
    baseURL: 'http://localhost:3000',
    trace: 'on-first-retry',
    screenshot: 'only-on-failure',
  },

  webServer: {
    // TestMarket Lab tətbiqi qonşu qovluqda yerləşir.
    // Playwright onu oradan başladır və qalxmasını gözləyir.
    command: 'npm start',
    cwd: '../testmarket-lab',
    url: 'http://localhost:3000',
    reuseExistingServer: !process.env.CI,
  },
});

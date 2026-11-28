// playwright.config.ts — hər rol üçün bir layihə
import { defineConfig } from '@playwright/test';

export default defineConfig({
  testDir: './tests',
  use: { baseURL: 'http://localhost:3000' },
  projects: [
    { name: 'setup', testMatch: /auth\.setup\.ts/ },
    {
      name: 'chromium',
      testIgnore: /admin\//,
      use: { storageState: 'auth/customer.json' },
      dependencies: ['setup'],
    },
    {
      name: 'admin-chromium',
      testMatch: /admin\/.*\.spec\.ts/,
      use: { storageState: 'auth/admin.json' },
      dependencies: ['setup'],
    },
  ],
});

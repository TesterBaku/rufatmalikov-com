import { defineConfig, devices } from '@playwright/test';

export default defineConfig({
  // Playwright-ın test fayllarını axtardığı qovluq
  testDir: './tests',

  // Tək bir testin öldürülməzdən əvvəl işləyə biləcəyi maksimum müddət
  timeout: 30_000,

  // expect() assertion-unun uğursuz olmadan əvvəl yenidən cəhd etdiyi maksimum müddət
  expect: {
    timeout: 5_000,
  },

  // Uğursuz testi neçə dəfə yenidən işlətmək (0 = yenidən cəhd yoxdur)
  retries: process.env.CI ? 2 : 0,

  // Neçə testin paralel işlədildiyi
  workers: process.env.CI ? 4 : undefined,

  // CI-də test.only()-i bloklayır — təsadüfi commit-lərin qarşısını alır
  forbidOnly: !!process.env.CI,

  // Çıxış formatları
  reporter: [
    ['html', { open: 'never' }],
    ['list'],
  ],

  // Bütün layihələr üçün paylaşılan brauzer seçimləri
  use: {
    baseURL: 'http://localhost:3000',
    trace: 'on-first-retry',
    screenshot: 'only-on-failure',
    video: 'off', // adətən 'retain-on-failure'; bu mühitdə ffmpeg yoxdur
  },

  // Brauzer layihələri
  projects: [
    { name: 'chromium', use: { ...devices['Desktop Chrome'] } },
    { name: 'firefox',  use: { ...devices['Desktop Firefox'] } },
    { name: 'webkit',   use: { ...devices['Desktop Safari'] } },
    {
      name: 'Mobile Chrome',
      use: { ...devices['Pixel 7'] },
      testMatch: /.*mobile.*/,
    },
  ],
});

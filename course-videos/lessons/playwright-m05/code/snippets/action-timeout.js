// Əməliyyat-başına vaxt aşımı (millisaniyə)
await page.getByRole('button', { name: 'Yavaş əməliyyat' })
  .click({ timeout: 60_000 });

// playwright.config.js-də qlobal əməliyyat vaxt aşımı
import { defineConfig } from '@playwright/test';

export default defineConfig({
  use: {
    actionTimeout: 10_000, // bütün əməliyyatlar üçün 10 saniyə
  },
});

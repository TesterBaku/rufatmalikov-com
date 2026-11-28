// fixtures/auth.fixture.ts
import { test as base, expect } from '@playwright/test';
import path from 'path';
import fs from 'fs';

const AUTH_DIR = path.join(__dirname, '..', 'auth');

// Daxili test-i bir customerPage fixture-ı ilə genişləndir
export const test = base.extend<{ customerPage: import('@playwright/test').Page }>({
  customerPage: async ({ browser }, use) => {
    const authFile = path.join(AUTH_DIR, 'customer.json');

    if (!fs.existsSync(authFile)) {
      // İlk işləmə: brauzer vasitəsilə daxil ol və sessiyanı keşlə
      const context = await browser.newContext();
      const page = await context.newPage();
      await page.goto('http://localhost:3000/auth/login');
      await page.locator('#email').fill('customer@test.io');
      await page.locator('#password').fill('customer123');
      await page.locator('button[type="submit"]').click();
      await page.locator('.alert.alert-success').waitFor();
      await context.storageState({ path: authFile });
      await context.close(); // bitti — bu kontekst yalnız login üçün lazım idi
    }

    // Keşlənmiş işləmə: sessiyanı saxlanmış JSON-dan bərpa et
    const context = await browser.newContext({ storageState: authFile });
    const page = await context.newPage();
    await use(page); // ← səhifəni testə ver
    await context.close(); // teardown test bitdikdən sonra işləyir
  },
});

export { expect };

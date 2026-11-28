// fixtures/auth.fixture.ts
import { test as base } from '@playwright/test';
import type { Page } from '@playwright/test';

async function login(page: Page, email: string, password: string) {
  await page.goto('/auth/login');
  await page.fill('#email', email);
  await page.fill('#password', password);
  await page.click('#login-btn');
  // Server girişdən sonra yönləndirir və uğur flash-ı göstərir.
  await page.waitForURL((url) => !url.pathname.startsWith('/auth/login'));
}

type AuthFixtures = {
  customerPage: Page;
  adminPage: Page;
};

export const test = base.extend<AuthFixtures>({
  customerPage: async ({ browser }, use) => {
    const context = await browser.newContext();
    const page = await context.newPage();
    await login(page, 'customer@test.io', 'customer123');
    await use(page);
    await context.close();
  },

  adminPage: async ({ browser }, use) => {
    const context = await browser.newContext();
    const page = await context.newPage();
    await login(page, 'admin@test.io', 'admin123');
    await use(page);
    await context.close();
  },
});

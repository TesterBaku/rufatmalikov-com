// tests/setup/auth.setup.ts
import { test as setup, expect } from '@playwright/test';

setup('müştəri kimi autentifikasiya', async ({ page }) => {
  await page.goto('/auth/login');
  await page.fill('#email', 'customer@test.io');
  await page.fill('#password', 'customer123');
  await page.click('#login-btn');
  await expect(page.locator('.alert-success')).toBeVisible();
  // connect.sid-i fayla saxlayır — UI girişi sessiya kukisini təyin edir.
  await page.context().storageState({ path: 'auth/customer.json' });
});

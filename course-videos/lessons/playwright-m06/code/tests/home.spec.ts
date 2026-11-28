import { test, expect } from '@playwright/test';

test('səhifə başlığı düzgündür', async ({ page }) => {
  await page.goto('/');
  await expect(page).toHaveTitle(/TestMarket/);
});

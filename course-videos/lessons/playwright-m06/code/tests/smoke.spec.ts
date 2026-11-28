import { test, expect } from '@playwright/test';

test('ana səhifə yüklənir @smoke', async ({ page }) => {
  await page.goto('/');
  await expect(page.locator('h1')).toBeVisible();
});

test('məhsullar səhifəsi yüklənir @smoke', async ({ page }) => {
  await page.goto('/products');
  await expect(page.locator('.product-card').first()).toBeVisible();
});

test('ödəniş daxil olmadıqda login-ə yönləndirir @regression', async ({ page }) => {
  await page.goto('/checkout');
  await expect(page).toHaveURL(/\/auth\/login/);
});

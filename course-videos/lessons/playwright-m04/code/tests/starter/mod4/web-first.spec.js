import { test, expect } from '@playwright/test';

test.beforeEach(async ({ page }) => {
  await page.goto('/products');
  // banner yalnız 1 saniyə sonra görünür — yavaş tətbiq kimi
  await page.evaluate(() => setTimeout(() => {
    document.body.insertAdjacentHTML('beforeend', '<p class="success-banner">OK</p>');
  }, 1000));
});

test('veb-first: yenidən cəhd edir', async ({ page }) => {
  await expect(page.locator('.success-banner')).toBeVisible();
});

test('YANLIŞ: bir dəfə yoxlayır', async ({ page }) => {
  const visible = await page.locator('.success-banner').isVisible();
  expect(visible).toBe(true);
});

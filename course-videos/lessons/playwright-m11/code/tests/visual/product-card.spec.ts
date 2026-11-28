import { test, expect } from '@playwright/test';

test('məhsul kartı bazis xəttinə uyğundur', async ({ page }) => {
  await page.goto('/');
  await expect(page.locator('.product-card').first()).toBeVisible();
  await expect(page.locator('.product-card').first())
    .toHaveScreenshot('product-card.png');
});

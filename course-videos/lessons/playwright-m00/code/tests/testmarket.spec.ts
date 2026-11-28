import { test, expect } from '@playwright/test';

test('TestMarket mağazası açılır', async ({ page }) => {
  await page.goto('/');
  await expect(page).toHaveTitle(/TestMarket Lab/);
});

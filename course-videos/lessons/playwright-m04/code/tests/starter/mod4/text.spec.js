import { test, expect } from '@playwright/test';

test('toHaveText — dəqiq uyğunluq', async ({ page }) => {
  await page.goto('/products');
  await expect(page.locator('h1')).toHaveText('All Products');
});

test('toContainText — alt string', async ({ page }) => {
  await page.goto('/products');
  await expect(page.locator('h1')).toContainText('Products');
});

test('toHaveText alt stringi qəbul etmir', async ({ page }) => {
  await page.goto('/products');
  await expect(page.locator('h1')).toHaveText('Products');
});

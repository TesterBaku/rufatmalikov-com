import { test, expect } from '@playwright/test';

test('value ilə seç', async ({ page }) => {
  await page.goto('/products');
  await page.locator('#category').selectOption('electronics');
  await page.getByRole('button', { name: 'Apply Filters' }).click();
  expect(await page.locator('.product-card').count()).toBeGreaterThan(0);
});

test('label ilə seç', async ({ page }) => {
  await page.goto('/products');
  await page.locator('#category').selectOption({ label: 'Electronics' });
  await page.getByRole('button', { name: 'Apply Filters' }).click();
  expect(await page.locator('.product-card').count()).toBeGreaterThan(0);
});

test('üçü birlikdə', async ({ page }) => {
  await page.goto('/products');
  await page.locator('#search').fill('Wireless');
  await page.locator('#category').selectOption('electronics');
  await page.locator('#sort').selectOption('price_asc');
  await page.getByRole('button', { name: 'Apply Filters' }).click();
  await expect(page.locator('.product-card, p:has-text("No products found")'))
    .toBeVisible();
});

import { test, expect } from '@playwright/test';

test('doldur, sonra dəyəri yoxla', async ({ page }) => {
  await page.goto('/products');
  await page.locator('#search').fill('Wireless');
  await expect(page.locator('#search')).toHaveValue('Wireless');

  await page.locator('#category').selectOption('electronics');
  await expect(page.locator('#category')).toHaveValue('electronics');
});

test('parol sahəsinin type atributu', async ({ page }) => {
  await page.goto('/auth/login');
  await expect(page.locator('#password')).toHaveAttribute('type', 'password');
});

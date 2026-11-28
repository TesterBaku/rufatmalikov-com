import { test, expect, Page } from '@playwright/test';

async function login(page: Page, email: string, password: string) {
  await page.goto('/auth/login');
  await page.getByLabel('Email').fill(email);
  await page.getByLabel('Password').fill(password);
  await page.getByRole('button', { name: 'Log In' }).click();
}

test('getByLabel + getByRole ilə login', async ({ page }) => {
  await login(page, 'customer@test.io', 'customer123');
  await expect(page.getByText('Logged in successfully!')).toBeVisible();
});

test('getByPlaceholder + getByTestId ilə axtarış', async ({ page }) => {
  await page.goto('/products');
  await page.getByPlaceholder('Search products...').fill('Wireless');
  await page.getByTestId('apply-filters').click();
  await expect(page.getByTestId('product-card')).toHaveCount(1);
});

test('filter({ hasText }) ilə düzgün kart', async ({ page }) => {
  await page.goto('/products');
  await page.locator('.product-card')
    .filter({ hasText: 'Wireless Mouse' })
    .getByRole('button', { name: 'Add to Cart' })
    .click();
  await expect(page.getByTestId('cart-count')).toHaveText('1');
});

test('admin: Total Products kartı', async ({ page }) => {
  await login(page, 'admin@test.io', 'admin123');
  await page.goto('/admin');
  const card = page.locator('.card').filter({ hasText: 'Total Products' });
  await expect(card.locator('p')).toHaveText('15');
});

test('admin: sifariş sırasını mətnə görə tap', async ({ page }) => {
  await login(page, 'admin@test.io', 'admin123');
  await page.goto('/admin/orders');
  const row = page.locator('tr.table-row').filter({ hasText: 'Test Customer' });
  await expect(row.locator('.badge')).toHaveText('delivered');
});

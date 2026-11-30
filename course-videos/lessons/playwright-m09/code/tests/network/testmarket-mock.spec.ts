import { test, expect } from '@playwright/test';

// /products serverdə render olunur: brauzerin yeganə sorğusu HTML sənədidir
test('mock cavab brauzerə çatır', async ({ page }) => {
  await page.route('**/products', route =>
    route.fulfill({
      status: 200,
      contentType: 'text/html; charset=utf-8',
      body: `<h1>All Products</h1>
             <div data-testid="product-card"><h3>Mock Məhsul</h3></div>`,
    })
  );
  await page.goto('/products');
  await expect(page.getByText('Mock Məhsul')).toBeVisible();
  await expect(page.getByText('Mechanical Keyboard')).toHaveCount(0);
});

test('500 xətası simulyasiya olunur', async ({ page }) => {
  await page.route('**/products', route =>
    route.fulfill({
      status: 500,
      contentType: 'text/html',
      body: '<h1>Internal Server Error</h1>',
    })
  );
  const response = await page.goto('/products');
  expect(response!.status()).toBe(500);
  await expect(page.getByText('Internal Server Error')).toBeVisible();
});

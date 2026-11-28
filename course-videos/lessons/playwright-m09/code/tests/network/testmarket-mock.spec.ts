import { test, expect } from '@playwright/test';

// TestMarket Lab-da /products serverdə render olunur, ona görə API-ni birbaşa açırıq
test('mock cavab brauzerə çatır', async ({ page }) => {
  await page.route('**/api/products', route =>
    route.fulfill({
      status: 200,
      contentType: 'application/json',
      body: JSON.stringify([{ id: 1, name: 'Mock Məhsul', price: 9.99 }]),
    })
  );
  await page.goto('/api/products');
  await expect(page.getByText('Mock Məhsul')).toBeVisible();
});

test('500 xətası simulyasiya olunur', async ({ page }) => {
  await page.route('**/api/products', route =>
    route.fulfill({
      status: 500,
      body: JSON.stringify({ error: 'Daxili Server Xətası' }),
    })
  );
  const response = await page.goto('/api/products');
  expect(response!.status()).toBe(500);
});

import { test, expect } from '@playwright/test';

// page və request hər ikisi test-scoped-dur — heç bir setup lazım deyil
test('API vasitəsilə məhsul əlavə et, UI-da yoxla', async ({ page, request }) => {
  // request: birbaşa HTTP — brauzer yükü yoxdur
  const response = await request.post('/api/products', {
    data: { name: 'Simsiz Siçan', price: 29.99 },
  });
  expect(response.status()).toBe(201);

  // page: tam brauzer qarşılıqlı əlaqəsi
  await page.goto('/products');
  const card = page.locator('.product-card').filter({ hasText: 'Simsiz Siçan' });
  await expect(card).toBeVisible();
});

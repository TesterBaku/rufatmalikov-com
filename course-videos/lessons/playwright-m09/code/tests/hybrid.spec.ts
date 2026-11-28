import { test, expect } from '@playwright/test';

test('API vasitəsilə yaradılan məhsul UI-da görünür', async ({ page, request }) => {
  // 1. API ilə məlumat yerləşdirin (sürətli)
  const res = await request.post('/api/products', {
    data: { name: 'E2E Vidget', price: 29.99, category: 'vidgetlər' },
  });
  expect(res.status()).toBe(201);

  // 2. Brauzerdə render olunduğunu yoxlayın (əsl test)
  await page.goto('/products');
  await expect(page.getByText('E2E Vidget')).toBeVisible();
});

import { test, expect } from '@playwright/test';

test('GET /api/products massiv qaytarır', async ({ request }) => {
  const res = await request.get('/api/products');
  expect(res.status()).toBe(200);

  const body = await res.json();
  expect(Array.isArray(body)).toBe(true);
  expect(body.length).toBeGreaterThan(0);
});

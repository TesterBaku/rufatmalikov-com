import { test, expect } from '@playwright/test';

test('POST /api/products məhsul yaradır', async ({ request }) => {
  const res = await request.post('/api/products', {
    data: { name: 'Klaviatura', price: 49.99, category: 'electronics' },
  });
  expect(res.status()).toBe(201);

  const body = await res.json();
  expect(body).toHaveProperty('id');
  expect(body.name).toBe('Klaviatura');
});

import { test, expect } from '@playwright/test';

test('DELETE /api/products/:id məhsulu silir', async ({ request }) => {
  const created = await request.post('/api/products', {
    data: { name: 'Silinəcək', price: 5, category: 'digər' },
  });
  const { id } = await created.json();

  const res = await request.delete(`/api/products/${id}`);
  expect(res.status()).toBe(200);
  expect((await res.json()).message).toBe('Product deleted');
});

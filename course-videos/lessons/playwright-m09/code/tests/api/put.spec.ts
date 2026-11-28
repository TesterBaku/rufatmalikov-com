import { test, expect } from '@playwright/test';

test('PUT /api/products/:id məhsulu yeniləyir', async ({ request }) => {
  // Əvvəlcə yeniləmək üçün məhsul yaradın
  const created = await request.post('/api/products', {
    data: { name: 'Köhnə Ad', price: 10, category: 'alətlər' },
  });
  const { id } = await created.json();

  // İndi yeniləyin
  const res = await request.put(`/api/products/${id}`, {
    data: { name: 'Yeni Ad', price: 19.99 },
  });
  expect(res.status()).toBe(200);
  const body = await res.json();
  expect(body.name).toBe('Yeni Ad');
});

// tests/db/order.spec.js
const { test, expect } = require('../../fixtures/db.fixture');

test('order persists to the database', async ({ request, db }) => {
  // hazırla: təmiz, proqnozlaşdırıla bilən baza üçün yenidən səp
  await request.post('/api/reset');

  // icra et: API vasitəsilə sifariş ver
  const res = await request.post('/api/orders', {
    data: { email: 'customer@test.io', items: [{ product_id: 1, quantity: 2 }] },
  });
  expect(res.status()).toBe(201);
  const { id: orderId } = await res.json();

  // yoxla: sifariş sətri düzgün status və cəmlə saxlanıldı
  const order = db
    .prepare('SELECT status, total FROM orders WHERE id = ?')
    .get(orderId);
  expect(order).toBeDefined();              // sətir ümumiyyətlə var — o saxlandı
  expect(order.status).toBe('pending');
  expect(order.total).toBeCloseTo(59.98);   // Wireless Mouse 29.99 x 2

  // yoxla: sətir maddələri saxlanıldı (JOIN orders -> order_items)
  const items = db
    .prepare(
      `SELECT oi.product_id, oi.quantity
         FROM orders o
         JOIN order_items oi ON oi.order_id = o.id
        WHERE o.id = ?`,
    )
    .all(orderId);
  expect(items).toEqual([{ product_id: 1, quantity: 2 }]);
});

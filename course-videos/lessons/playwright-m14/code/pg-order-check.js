const { Client } = require('pg');

// Kimlik məlumatları mühitdən gəlir, heç vaxt sabit kodlanmır.
const client = new Client({ connectionString: process.env.DATABASE_URL });
// məsələn postgresql://testuser:testpass@localhost:5432/testmarket
await client.connect();

const { rows } = await client.query(
  'SELECT status, total FROM orders WHERE id = $1',   // $1, ? yox
  [orderId],
);
await client.end();

expect(rows).toHaveLength(1);                            // sifariş sətri var
expect(rows[0].status).toBe('pending');
// pg NUMERIC-i sətir kimi qaytarır
expect(parseFloat(rows[0].total)).toBeCloseTo(59.98);

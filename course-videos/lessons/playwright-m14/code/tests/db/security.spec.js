// tests/db/security.spec.js
const { test, expect } = require('../../fixtures/db.fixture');

test('password is stored hashed', async ({ db }) => {
  const row = db
    .prepare('SELECT password FROM users WHERE email = ?')
    .get('customer@test.io');
  const stored = row.password;

  expect(stored).not.toBe('customer123');       // heç vaxt açıq-mətn parol
  expect(stored.startsWith('$2')).toBe(true);    // bcrypt hash
  expect(stored).toHaveLength(60);               // bcrypt hash-ləri 60 simvoldur
});

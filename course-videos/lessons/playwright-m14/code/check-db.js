const Database = require('better-sqlite3');
const path = require('path');

// Bunu öz TestMarket Lab klonunun verilənlər bazası faylına yönəlt.
const DB_PATH = path.resolve(__dirname, '../testmarket-lab/data/testmarket.db');

const db = new Database(DB_PATH, { readonly: true, fileMustExist: true });

const row = db
  .prepare('SELECT id, name, stock FROM products WHERE slug = ?')
  .get('wireless-mouse');
// -> 1 Wireless Mouse 50  (təzə səpilmiş DB-də)
console.log(row.id, row.name, row.stock);

db.close();

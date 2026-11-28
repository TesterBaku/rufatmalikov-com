const Database = require('better-sqlite3');
const path = require('path');

const DB_PATH = path.resolve(__dirname, '../testmarket-lab/data/testmarket.db');
const db = new Database(DB_PATH, { readonly: true, fileMustExist: true });

// yalnız-oxu bağlantı ilə yazmağa cəhd
db.prepare('INSERT INTO products (name, slug, price) VALUES (?, ?, ?)')
  .run('Test Mouse', 'test-mouse', 9.99);

// fixtures/db.fixture.js
const base = require('@playwright/test');
const Database = require('better-sqlite3');
const path = require('path');

// Bunu öz TestMarket Lab klonunun verilənlər bazası faylına yönəlt.
const DB_PATH = path.resolve(__dirname, '../../testmarket-lab/data/testmarket.db');

exports.test = base.test.extend({
  db: async ({}, use) => {
    const db = new Database(DB_PATH, { readonly: true, fileMustExist: true });
    await use(db);
    db.close();
  },
});
exports.expect = base.expect;

const { test: base } = require('@playwright/test');
const path = require('path');

const CUSTOMER_AUTH = path.resolve(__dirname, '../auth/customer.json');
const ADMIN_AUTH    = path.resolve(__dirname, '../auth/admin.json');

exports.test = base.extend({
  customerPage: async ({ browser }, use) => {
    const context = await browser.newContext({ storageState: CUSTOMER_AUTH });
    const page = await context.newPage();
    await use(page);
    await context.close();
  },
  adminPage: async ({ browser }, use) => {
    const context = await browser.newContext({ storageState: ADMIN_AUTH });
    const page = await context.newPage();
    await use(page);
    await context.close();
  },
});

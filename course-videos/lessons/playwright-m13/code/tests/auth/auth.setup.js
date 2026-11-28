const { test: setup } = require('@playwright/test');

const users = [
  { email: 'customer@test.io', password: 'customer123', file: 'auth/customer.json' },
  { email: 'admin@test.io', password: 'admin123', file: 'auth/admin.json' },
];

for (const u of users) {
  setup(`login: ${u.email}`, async ({ page }) => {
    await page.goto('/auth/login');
    await page.locator('#email').fill(u.email);
    await page.locator('#password').fill(u.password);
    await page.locator('#login-btn').click();
    await page.waitForURL((url) => !url.pathname.startsWith('/auth/login'));
    await page.context().storageState({ path: u.file });
  });
}

// Vəziyyəti saxlamaq: uğurlu girişdən sonra
await page.context().storageState({ path: 'auth/customer.json' });

// Vəziyyəti yükləmək: yeni kontekst yaradanda
const context = await browser.newContext({
  storageState: 'auth/customer.json',
});

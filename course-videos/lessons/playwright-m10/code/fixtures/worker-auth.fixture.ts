export const test = base.extend<TestAuthFixtures, WorkerAuthFixtures>({
  // Worker prosesi başına bir daxil olmuş kontekst.
  customerContext: [async ({ browser }, use) => {
    const context = await browser.newContext();
    const page = await context.newPage();
    await page.goto('/auth/login');
    await page.fill('#email', 'customer@test.io');
    await page.fill('#password', 'customer123');
    await page.click('#login-btn');
    await page.waitForURL((url) => !url.pathname.startsWith('/auth/login'));
    await page.close();
    await use(context);
    await context.close();
  }, { scope: 'worker' }],

  // Hər test üçün paylaşılan autentifikasiya kontekstində təzə səhifə.
  customerPage: async ({ customerContext }, use) => {
    const page = await customerContext.newPage();
    await use(page);
    await page.close();
  },
});

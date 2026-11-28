export const test = base.extend<{}, { sharedApiClient: ApiClient }>({
  // Worker-scoped: worker başına bir dəfə yaradılır, testlər arasında paylaşılır
  sharedApiClient: [
    async ({}, use) => {
      const client = await ApiClient.connect('http://localhost:3000');
      await use(client);
      await client.disconnect(); // worker bağlandıqda bir dəfə çağırılır
    },
    { scope: 'worker' },
  ],

  // Test-scoped (standart): hər test üçün yenidən yaradılır
  isolatedPage: async ({ browser }, use) => {
    const context = await browser.newContext();
    const page = await context.newPage();
    await use(page);
    await context.close();
  },
});

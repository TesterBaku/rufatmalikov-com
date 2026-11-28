import { test as base } from '@playwright/test';

export const test = base.extend({
  cleanDatabase: async ({ request }, use) => {
    // SETUP: testdən əvvəl verilənlər bazasını sıfırla
    await request.post('/api/test/reset');

    await use(undefined); // ← test burada işləyir

    // TEARDOWN: lazım olduqda sonra təmizlə
    // (növbəti test hər halda sıfırlayırsa çox vaxt lazım deyil)
  },
});

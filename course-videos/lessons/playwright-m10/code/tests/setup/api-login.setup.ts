// tests/setup/api-login.setup.ts
import { test as setup, expect } from '@playwright/test';

setup('API ilə müştəri kimi giriş', async ({ request }) => {
  // Forma endpoint-i yönləndirir və connect.sid sessiya kukisini təyin edir
  const response = await request.post('/auth/login', {
    form: { email: 'customer@test.io', password: 'customer123' },
  });
  expect(response.ok()).toBeTruthy();

  // Kuki request kontekstinin kuki qabındadır: onu saxlayırıq
  await request.storageState({ path: 'auth/customer.json' });
});

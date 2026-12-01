// global-setup.ts — bütün worker-lərdən əvvəl bir dəfə işləyir
import { request } from '@playwright/test';

export default async function globalSetup() {
  const api = await request.newContext({
    baseURL: process.env.BASE_URL ?? 'http://localhost:3000',
  });
  await api.post('/api/test/reset'); // bütün işlətmə üçün bir dəfə sıfırla
  await api.dispose();
}

import { test, expect } from '../fixtures/auth.fixture';

test('autentifikasiya edilmiş istifadəçi profilinə çatır',
  async ({ customerPage }) => {
  await customerPage.goto('/auth/profile');
  // /auth/profile qorunur — ora çatmaq fixture-ın işlədiyini sübut edir
  await expect(customerPage.locator('h1')).toContainText('Hello');
});

import { test } from '@playwright/test';
import { LoginPage } from './pages/LoginPage';

test('admin can login to dashboard', async ({ page }) => {
  const loginPage = new LoginPage(page);
  await page.goto('/auth/login');
  await loginPage.login('admin@test.io', 'admin123');
});

import { test, expect } from '@playwright/test';
import { LoginPage } from '../pages/LoginPage';

test('uğurlu giriş flash mesajı göstərir', async ({ page }) => {
  const loginPage = new LoginPage(page);
  await loginPage.goto();
  await loginPage.login('customer@test.io', 'customer123');
  await expect(loginPage.flashSuccess).toBeVisible(); // BasePage-dən
});

import { test, expect } from '@playwright/test';

test.describe('Admin assertion-ları', () => {
  test('admin məhsullar: sətirlər və New Product', async ({ page }) => {
    await page.goto('/auth/login');
    await page.locator('#email').fill('admin@test.io');
    await page.locator('#password').fill('admin123');
    await page.getByTestId('login-submit').click();

    await page.goto('/admin/products');
    await expect(page.locator('.table-row')).not.toHaveCount(0);
    await expect(page.getByRole('link', { name: 'New Product' })).toBeVisible();
  });

  test('müştəri /admin-dən xəta ilə yönləndirilir', async ({ page }) => {
    await page.goto('/auth/login');
    await page.locator('#email').fill('customer@test.io');
    await page.locator('#password').fill('customer123');
    await page.getByTestId('login-submit').click();

    await page.goto('/admin');

    // /admin-dən yönləndirilir (admin olmayanlar ana səhifəyə gedir)...
    await expect(page).not.toHaveURL(/\/admin/);
    // ...və giriş-rədd flash-ı həmin səhifədə render olunur
    await expect(page.locator('.alert.alert-error')).toContainText('Access denied');
  });
});

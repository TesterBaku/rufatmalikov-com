import { test, expect } from '@playwright/test';

test.describe('Ödəniş yönləndirməsi', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('/auth/login');
    await page.locator('#email').fill('customer@test.io');
    await page.locator('#password').fill('customer123');
    await page.getByTestId('login-submit').click();

    await page.goto('/products');
    await page.getByTestId('add-to-cart').first().click();
    await page.goto('/checkout');
  });

  test('sifariş vermək sifariş səhifəsinə yönləndirir', async ({ page }) => {
    await page.locator('#shipping_name').fill('Jane Doe');
    await page.locator('#shipping_address').fill('123 Main Street');
    await page.locator('#shipping_city').fill('Portland');
    await page.locator('#shipping_zip').fill('97201');

    // Click avtomatik gözləyir; toHaveURL yönləndirmə gələnə qədər yenidən cəhd edir
    await page.getByTestId('place-order').click();
    await expect(page).toHaveURL(/\/orders\/\d+/);
  });
});

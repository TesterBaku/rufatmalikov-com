import { test, expect } from '@playwright/test';

test.describe('Ödəniş assertion-ları', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('/auth/login');
    await page.locator('#email').fill('customer@test.io');
    await page.locator('#password').fill('customer123');
    await page.getByTestId('login-submit').click();

    await page.goto('/products');
    await page.getByTestId('add-to-cart').first().click();
    await page.goto('/checkout');
  });

  test('sifariş vermək təsdiq səhifəsinə aparır', async ({ page }) => {
    await page.locator('#shipping_name').fill('Jane Doe');
    await page.locator('#shipping_address').fill('123 Main Street');
    await page.locator('#shipping_city').fill('Portland');
    await page.locator('#shipping_zip').fill('97201');
    await page.getByTestId('place-order').click();

    // Dinamik sifariş URL-i — regex ilə uyğunlaşdır
    await expect(page).toHaveURL(/\/orders\/\d+/);
    // Başlıq "Order Confirmation" oxuyur — alt string uyğunluğu
    await expect(page.locator('h1')).toContainText('Order');
    await expect(page.getByTestId('flash-success')).toBeVisible();
  });

  test('boş forma HTML5 validasiyası ilə bloklanır', async ({ page }) => {
    // Məcburi sahələr göndərməni client tərəfdə dayandırır
    await page.getByTestId('place-order').click();
    await expect(page).toHaveURL(/\/checkout/);
  });
});

import { test, expect } from '@playwright/test';

test.describe('Checkout', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('/auth/login');
    await page.locator('#email').fill('customer@test.io');
    await page.locator('#password').fill('customer123');
    await page.locator('#login-btn').click();

    await page.goto('/products');
    await page.locator('[data-testid="add-to-cart"]').first().click();
    await page.goto('/checkout');
  });

  test('tam form', async ({ page }) => {
    await page.locator('#shipping_name').fill('Jane Doe');
    await page.locator('#shipping_address').fill('123 Main Street');
    await page.locator('#shipping_city').fill('Portland');
    await page.locator('#shipping_zip').fill('97201');
    await page.locator('#place-order').click();
    await expect(page).toHaveURL(/\/orders\/\d+/);
    await expect(page.locator('h1')).toContainText('Order');
  });

  test('Tab ilə', async ({ page }) => {
    const opts = { delay: 20 };
    await page.locator('#shipping_name').pressSequentially('John Smith', opts);
    await page.locator('#shipping_name').press('Tab');
    await page.locator('#shipping_address').pressSequentially('456 Oak Ave', opts);
    await page.locator('#shipping_address').press('Tab');
    await page.locator('#shipping_city').pressSequentially('Seattle', opts);
    await page.locator('#shipping_city').press('Tab');
    await page.locator('#shipping_zip').pressSequentially('98101', opts);
    await page.locator('#place-order').click();
    await expect(page).toHaveURL(/\/orders\/\d+/);
  });

  test('boş form', async ({ page }) => {
    await page.locator('#place-order').click();
    await expect(page).toHaveURL('/checkout');   // required sahələr bloklayır
  });
});

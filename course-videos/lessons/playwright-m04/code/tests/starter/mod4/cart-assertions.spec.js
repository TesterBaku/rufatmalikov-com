import { test, expect } from '@playwright/test';

test.describe('Səbət assertion-ları', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('/auth/login');
    await page.locator('#email').fill('customer@test.io');
    await page.locator('#password').fill('customer123');
    await page.getByTestId('login-submit').click();
    await expect(page.locator('.alert.alert-success')).toBeVisible();
  });

  test('boş səbət boş vəziyyət mesajını göstərir', async ({ page }) => {
    await page.goto('/cart');

    await expect(page.getByText('Your cart is empty')).toBeVisible();
    await expect(page.locator('.cart-table .table-row')).toHaveCount(0);
    await expect(page.locator('.total-row h3')).not.toBeVisible();
  });

  test('dolu səbət: sətirlər, cəm, ödəniş keçidi', async ({ page }) => {
    await page.goto('/products');
    await page.getByTestId('add-to-cart').first().click();
    await page.goto('/cart');

    await expect(page.locator('.cart-table .table-row')).not.toHaveCount(0);
    await expect(page.locator('.total-row h3')).toBeVisible();
    await expect(
      page.getByRole('link', { name: 'Proceed to Checkout' })
    ).toBeVisible();
  });
});

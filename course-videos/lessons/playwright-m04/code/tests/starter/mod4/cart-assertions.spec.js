import { test, expect } from '@playwright/test';

test.describe('Səbət assertion-ları', () => {
  test.beforeEach(async ({ page }) => {
    // Hər test öz təzə istifadəçisi və öz boş səbəti ilə
    const id = `${Date.now()}${Math.random().toString(36).slice(2, 6)}`;
    const email = `shopper-${id}@test.io`;
    await page.goto('/auth/register');
    await page.locator('#name').fill('Test Shopper');
    await page.locator('#email').fill(email);
    await page.locator('#password').fill('secret123');
    await page.getByTestId('register-submit').click();
    await expect(page.getByTestId('flash-success')).toBeVisible();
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

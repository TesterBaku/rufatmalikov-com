import { test, expect } from '@playwright/test';
import { CartPage } from '../pages/CartPage';

test('boş səbət mesajı görünür', async ({ page }) => {
  const cartPage = new CartPage(page);
  await cartPage.goto();
  await expect(cartPage.emptyCartMessage).toBeVisible();
});

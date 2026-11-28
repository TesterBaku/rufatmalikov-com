import { test, expect } from '@playwright/test';
import { faker } from '@faker-js/faker';
import { PageManager } from '../pages/PageManager';

test('təsadüfi çatdırılma məlumatları ilə ödəniş', async ({ page }) => {
  const pm = new PageManager(page);

  await pm.loginPage.goto();
  await pm.loginPage.login('customer@test.io', 'customer123');

  await pm.productsPage.goto();
  await pm.productsPage.addFirstToCart();

  await pm.navPage.goToCart();
  await pm.cartPage.proceedToCheckout();
  await pm.checkoutPage.fillShippingDetails({
    name: faker.person.fullName(),
    address: faker.location.streetAddress(),
    city: faker.location.city(),
    zip: faker.location.zipCode(),
  });
  await pm.checkoutPage.placeOrder();

  await expect(page).toHaveURL(/\/orders\/\d+/);
});

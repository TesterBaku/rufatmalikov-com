import { test, expect } from '@playwright/test';
import { faker } from '@faker-js/faker';
import { PageManager } from '../pages/PageManager';

test('təsadüfi çatdırılma məlumatları ilə ödəniş', async ({ page }) => {
  const pm = new PageManager(page);

  // Yalnız bu test üçün tamamilə yeni müştəri: öz, boş səbəti olur
  await pm.registerPage.goto();
  await pm.registerPage.register({
    name: faker.person.fullName(),
    email: `user.${faker.string.uuid()}@example.com`, // UUID: hər dəfə unikal
    password: faker.internet.password({ length: 12 }),
  });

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

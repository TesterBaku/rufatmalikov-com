import { test, expect } from '../fixtures/pages.fixture';

test('səbətə əlavə et və sayı yoxla',
  async ({ loginPage, productsPage, cartPage }) => {
  await loginPage.goto();
  await loginPage.login('customer@test.io', 'customer123');
  await productsPage.goto();
  await productsPage.addFirstItemToCart();
  await cartPage.goto();
  expect(await cartPage.getItemCount()).toBe(1);
});

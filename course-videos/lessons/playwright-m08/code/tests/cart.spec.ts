import { test, expect } from '../fixtures/pages.fixture';

test('səbətə əlavə et və sayı yoxla',
  async ({ freshCustomer, productsPage, cartPage }) => {
  // freshCustomer: bu testin öz müştərisi, artıq daxil olub, səbəti boşdur
  await productsPage.goto();
  await productsPage.addFirstToCart();
  await cartPage.goto();
  expect(await cartPage.getItemCount()).toBe(1);
});

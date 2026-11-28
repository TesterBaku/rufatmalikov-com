import { test, expect } from '@playwright/test';
import { ProductsPage } from '../pages/ProductsPage';

test('axtarış uyğun məhsulları qaytarır', async ({ page }) => {
  const productsPage = new ProductsPage(page);
  await productsPage.goto();
  await productsPage.searchFor('Mouse');

  const adlar = await productsPage.getDisplayedProductNames();
  expect(adlar.some(ad => ad.toLowerCase().includes('mouse'))).toBe(true);
});

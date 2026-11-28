import { test, expect } from '@playwright/test';

test.describe('Məhsullar Səhifəsi', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('/products');
  });

  test('məhsul kartlarını göstərir', async ({ page }) => {
    // page artıq /products-dadır — burada goto() lazım deyil
    await expect(page.locator('.product-card').first()).toBeVisible();
  });

  test('axtarış nəticələri filtrləyir', async ({ page }) => {
    // /products-da da
    await page.fill('#search', 'Wireless');
    await page.click('#apply-filters');
    await expect(page.locator('.product-card')).not.toHaveCount(0);
  });

  test.afterEach(async ({ page }, testInfo) => {
    if (testInfo.status !== 'passed') {
      // isteğe bağlı: uğursuzluqda əlavə data qeyd edin ya da əldə edin
      console.log('Test uğursuz oldu:', testInfo.title);
    }
  });
});

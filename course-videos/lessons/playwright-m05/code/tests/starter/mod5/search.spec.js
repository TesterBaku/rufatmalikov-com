// SONRA (veb-first — sabit yuxular yoxdur)
import { test, expect } from '@playwright/test';

test('məhsul axtarışı', async ({ page }) => {
  await page.goto('/products');
  await page.locator('#search').fill('Wireless');
  await page.locator('#apply-filters').click();

  await expect(page.locator('.product-card')).not.toHaveCount(0);
  await expect(page).toHaveURL(/[?&]search=Wireless/);
});

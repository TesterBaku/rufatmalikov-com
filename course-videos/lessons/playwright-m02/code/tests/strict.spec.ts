import { test } from '@playwright/test';

test('strict mode pozuntusu', async ({ page }) => {
  await page.goto('/products');
  await page.locator('button').click();   // XƏTA: hansı düymə?
});

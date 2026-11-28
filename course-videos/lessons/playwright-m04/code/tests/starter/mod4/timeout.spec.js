import { test, expect } from '@playwright/test';

test('qısa vaxt aşımı — tez uğursuz ol', async ({ page }) => {
  await page.goto('/products');
  await expect(page.locator('.instant-feedback')).toBeVisible({ timeout: 1_000 });
});

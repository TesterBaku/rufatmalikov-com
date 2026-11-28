// ƏVVƏL (flaky — hər yerdə sabit yuxular)
import { test, expect } from '@playwright/test';

test('məhsul axtarışı', async ({ page }) => {
  await page.goto('/products');
  await page.waitForTimeout(1500);

  await page.fill('#search', 'Wireless');
  await page.waitForTimeout(800);

  await page.click('#apply-filters');
  await page.waitForTimeout(3000);

  const count = await page.locator('.product-card').count();
  expect(count).toBeGreaterThan(0);

  await page.waitForTimeout(500);
  expect(page.url()).toContain('search=Wireless');
});

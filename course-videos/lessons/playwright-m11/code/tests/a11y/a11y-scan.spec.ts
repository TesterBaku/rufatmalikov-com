import { test, expect } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';

test('ana səhifə əlçatımlılıq skanından keçir', async ({ page }) => {
  await page.goto('/');
  await expect(page.locator('.product-card').first()).toBeVisible();

  const accessibilityScanResults = await new AxeBuilder({ page }).analyze();

  expect(accessibilityScanResults.violations).toEqual([]);
});

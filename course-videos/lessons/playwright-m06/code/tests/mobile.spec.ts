import { test, expect } from '@playwright/test';

test('mobil menyu düyməsi görünür', async ({ page, isMobile }) => {
  test.skip(!isMobile, 'yalnız mobil layihədə');
  await page.goto('/');
  await expect(page.getByTestId('nav-toggle')).toBeVisible();
});

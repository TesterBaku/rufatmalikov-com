import { test, expect } from '@playwright/test';

test('müştəri admin panelinə çata bilmir', async ({ page }) => {
  await page.goto('/admin');
  await expect(page).toHaveURL('/');
  await expect(page.locator('[data-testid="flash-error"]')).toBeVisible();
});

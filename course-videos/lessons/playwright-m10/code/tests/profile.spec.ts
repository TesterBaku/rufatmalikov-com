import { test, expect } from '@playwright/test';

test('müştəri profil linkini görür', async ({ page }) => {
  await page.goto('/');
  await expect(page.locator('[data-testid="nav-profile"]')).toBeVisible();
});

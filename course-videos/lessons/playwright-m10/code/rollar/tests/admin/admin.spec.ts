import { test, expect } from '@playwright/test';

test('admin admin panelinə çatır', async ({ page }) => {
  await page.goto('/admin');
  await expect(page.locator('h1')).toContainText('Admin');
});

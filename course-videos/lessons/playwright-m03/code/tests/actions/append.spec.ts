import { test, expect } from '@playwright/test';

test('pressSequentially əlavə edir', async ({ page }) => {
  await page.goto('/auth/register');
  const name = page.locator('#name');
  await name.fill('old value');

  await name.pressSequentially(' new suffix');
  await expect(name).toHaveValue('old value new suffix');

  await name.fill('fresh value');
  await expect(name).toHaveValue('fresh value');
});

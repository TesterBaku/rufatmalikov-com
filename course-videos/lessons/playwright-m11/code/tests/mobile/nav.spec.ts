import { test, expect } from '@playwright/test';

test('mobil naviqasiya hamburger menyudadır', async ({ page }) => {
  await page.goto('/');

  // Toggle düyməsi yalnız dar enlərdə görünür
  const toggle = page.getByRole('button', { name: 'Open navigation' });
  await expect(toggle).toBeVisible();

  // Linklər menyunu açana qədər gizlidir
  await expect(page.getByTestId('nav-products')).not.toBeVisible();

  await toggle.click();
  await expect(page.getByTestId('nav-products')).toBeVisible();
});

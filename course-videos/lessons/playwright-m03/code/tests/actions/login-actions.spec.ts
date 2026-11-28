import { test, expect } from '@playwright/test';

test.describe('Login', () => {

  test('fill()', async ({ page }) => {
    await page.goto('/auth/login');
    await page.locator('#email').fill('customer@test.io');
    await page.locator('#password').fill('customer123');
    await page.getByRole('button', { name: 'Log In' }).click();
    await expect(page.locator('.alert.alert-success')).toBeVisible();
  });

  test('pressSequentially()', async ({ page }) => {
    await page.goto('/auth/login');
    await page.locator('#email').pressSequentially('customer@test.io', { delay: 30 });
    await page.locator('#password').pressSequentially('customer123', { delay: 30 });
    await page.getByRole('button', { name: 'Log In' }).click();
    await expect(page.locator('.alert.alert-success')).toBeVisible();
  });

  test('Enter ilə göndər', async ({ page }) => {
    await page.goto('/auth/login');
    await page.locator('#email').fill('customer@test.io');
    await page.locator('#password').fill('customer123');
    await page.locator('#password').press('Enter');
    await expect(page.locator('.alert.alert-success')).toBeVisible();
  });
});

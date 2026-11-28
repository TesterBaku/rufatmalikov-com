import { test, expect } from '@playwright/test';

test('Control+A və Delete', async ({ page }) => {
  await page.goto('/auth/register');
  await page.locator('#name').fill('Some text to clear');
  await page.locator('#name').click();
  await page.keyboard.press('Control+A');
  await page.keyboard.press('Delete');
  expect(await page.locator('#name').inputValue()).toBe('');
});

test('kopyala və yapışdır', async ({ page }) => {
  await page.goto('/auth/login');
  await page.locator('#email').fill('customer@test.io');
  await page.locator('#email').click();
  await page.keyboard.press('Control+A');
  await page.keyboard.press('Control+C');
  await page.locator('#email').press('Tab');
  await page.keyboard.press('Control+V');
  expect(await page.locator('#password').inputValue()).toBe('customer@test.io');
});

test('Backspace', async ({ page }) => {
  await page.goto('/auth/register');
  await page.locator('#name').fill('Product Launch Event');
  for (let i = 0; i < 6; i++) {
    await page.keyboard.press('Backspace');
  }
  expect(await page.locator('#name').inputValue()).toBe('Product Launch');
});

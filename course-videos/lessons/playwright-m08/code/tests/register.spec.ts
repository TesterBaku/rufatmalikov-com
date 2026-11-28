import { test, expect } from '../fixtures/test-data.fixture';

test('yeni istifadəçi qeydiyyatdan keçə bilər', async ({ page, newUser }) => {
  const user = newUser();

  await page.goto('/auth/register');
  await page.locator('#name').fill(user.name);
  await page.locator('#email').fill(user.email);
  await page.locator('#password').fill(user.password);
  await page.locator('button[type="submit"]').click();

  await expect(page.locator('.flash-success')).toBeVisible();
});

import { test, expect } from '../fixtures';

test('tam iş axışı', async ({ customerPage, newUser }) => {
  const first = newUser();
  const second = newUser();
  expect(first.email).not.toBe(second.email); // iki çağırış — iki fərqli istifadəçi

  await customerPage.goto('/auth/profile');
  await expect(customerPage.locator('h1')).toContainText('Hello');
});

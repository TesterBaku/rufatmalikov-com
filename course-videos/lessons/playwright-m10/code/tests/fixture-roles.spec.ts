import { test } from '../fixtures/auth.fixture';
import { expect } from '@playwright/test';

test('daxil olmuş müştəri profil linkini görür', async ({ customerPage }) => {
  await customerPage.goto('/');
  await expect(customerPage.locator('[data-testid="nav-profile"]')).toBeVisible();
});

test('admin admin panelinə çata bilir', async ({ adminPage }) => {
  await adminPage.goto('/admin');
  await expect(adminPage.locator('h1')).toContainText('Admin');
});

test('müştəri admin panelinə çata bilmir', async ({ customerPage }) => {
  await customerPage.goto('/admin');
  // /unauthorized yoxdur — admin olmayan flash xətası ilə ana səhifəyə gedir.
  await expect(customerPage).toHaveURL('/');
  await expect(customerPage.locator('[data-testid="flash-error"]')).toBeVisible();
});

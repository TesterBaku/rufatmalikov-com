import { test, expect } from '@playwright/test';

test.describe('Checkout', () => {
  // Hamısı eyni customer səbətini paylaşır: paralel yox, ardıcıl işlət
  test.describe.configure({ mode: 'serial' });

  test.beforeEach(async ({ page }) => {
    // ... əvvəlki kimi

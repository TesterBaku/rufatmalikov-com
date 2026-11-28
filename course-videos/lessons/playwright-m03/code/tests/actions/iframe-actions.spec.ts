import { test, expect } from '@playwright/test';

test.describe('Iframe', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('/products');
    await page.evaluate(() => {
      const iframe = document.createElement('iframe');
      iframe.id = 'payment-iframe';
      iframe.srcdoc =
        '<label>Card number <input id="card" /></label>' +
        '<label>CVV <input id="cvv" /></label>' +
        '<button id="pay">Pay Now</button>';
      document.body.appendChild(iframe);
    });
  });

  test('iframe içində doldur', async ({ page }) => {
    const frame = page.frameLocator('#payment-iframe');
    await frame.locator('#card').fill('4111 1111 1111 1111');
    await frame.locator('#cvv').fill('123');
    await expect(frame.locator('#card')).toHaveValue('4111 1111 1111 1111');
    await frame.getByRole('button', { name: 'Pay Now' }).click();
  });

  test('page içini görmür', async ({ page }) => {
    // #card iframe içindədir — page lokatoru heç nə tapmır
    await expect(page.locator('#card')).toHaveCount(0);
    // …amma frameLocator vasitəsilə eyni selektor onu tapır
    const frame = page.frameLocator('#payment-iframe');
    await expect(frame.locator('#card')).toHaveCount(1);
  });
});

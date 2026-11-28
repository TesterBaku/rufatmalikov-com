import { test, expect } from '@playwright/test';

test('soft assertion-larla panel smoke yoxlaması', async ({ page }) => {
  await page.goto('/products');

  // Dörd stat vidgeti olan mock panel inject edin
  await page.evaluate(() => {
    const panel = document.createElement('div');
    panel.id = 'dashboard';
    panel.innerHTML = `
      <div data-testid="widget-revenue">Revenue: $12,400</div>
      <div data-testid="widget-orders">Orders: 87</div>
      <div data-testid="widget-users">Users: 1,203</div>
      <div data-testid="widget-products">Products: 56</div>`;
    document.body.appendChild(panel);
  });

  // Soft assertion-lar: əvvəlki biri uğursuz olsa belə hər vidget yoxlanılır,
  // və bütün uğursuzluqlar testin sonunda birlikdə bildirilir.
  await expect.soft(page.getByTestId('widget-revenue')).toBeVisible();
  await expect.soft(page.getByTestId('widget-orders')).toBeVisible();
  await expect.soft(page.getByTestId('widget-users')).toBeVisible();
  await expect.soft(page.getByTestId('widget-products')).toBeVisible();

  // İstəyə bağlı qapı: soft uğursuzluq olubsa, testi uğursuz et
  expect(test.info().errors).toHaveLength(0);
});

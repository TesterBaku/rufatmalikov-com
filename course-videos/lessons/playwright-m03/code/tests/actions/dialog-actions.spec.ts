import { test, expect } from '@playwright/test';

test.describe('Dialoq', () => {

  test('confirm: accept', async ({ page }) => {
    await page.goto('/products');

    // Nəticəni data-result-a yazan "Delete" düyməsi inject edin
    await page.evaluate(() => {
      const btn = document.createElement('button');
      btn.id = 'confirm-btn';
      btn.textContent = 'Delete';
      btn.addEventListener('click', () => {
        const ok = confirm('Are you sure you want to delete this item?');
        btn.dataset.result = ok ? 'accepted' : 'dismissed';
      });
      document.body.appendChild(btn);
    });

    // Handler-i dialoqu tetikləyən klikdən ƏVVƏL qeydiyyatdan keçirin
    page.on('dialog', async (dialog) => {
      expect(dialog.type()).toBe('confirm');
      expect(dialog.message()).toContain('Are you sure');
      await dialog.accept();
    });

    await page.locator('#confirm-btn').click();
    const btn = page.locator('#confirm-btn');
    await expect(btn).toHaveAttribute('data-result', 'accepted');
  });

  test('confirm: dismiss', async ({ page }) => {
    await page.goto('/products');
    await page.evaluate(() => {
      const btn = document.createElement('button');
      btn.id = 'confirm-btn';
      btn.addEventListener('click', () => {
        const ok = confirm('Delete this item?');
        btn.dataset.result = ok ? 'accepted' : 'dismissed';
      });
      document.body.appendChild(btn);
    });

    page.on('dialog', (dialog) => dialog.dismiss());

    await page.locator('#confirm-btn').click();
    const btn = page.locator('#confirm-btn');
    await expect(btn).toHaveAttribute('data-result', 'dismissed');
  });

  test('prompt: mətnlə cavab', async ({ page }) => {
    await page.goto('/products');
    await page.evaluate(() => {
      const out = document.createElement('p');
      out.id = 'prompt-output';
      document.body.appendChild(out);
      const btn = document.createElement('button');
      btn.id = 'prompt-btn';
      btn.addEventListener('click', () => {
        out.textContent = prompt('Enter a coupon code:') || '';
      });
      document.body.appendChild(btn);
    });

    page.on('dialog', (dialog) => dialog.accept('SAVE10'));

    await page.locator('#prompt-btn').click();
    await expect(page.locator('#prompt-output')).toHaveText('SAVE10');
  });
});

import { test, expect } from '@playwright/test';
import path from 'node:path';
import fs from 'node:fs';

test('fayl yolu ilə', async ({ page }) => {
  await page.goto('/auth/register');

  const tmpDir = path.join(__dirname, '..', '..', 'tmp');
  if (!fs.existsSync(tmpDir)) fs.mkdirSync(tmpDir, { recursive: true });
  const testFile = path.join(tmpDir, 'test-upload.txt');
  fs.writeFileSync(testFile, 'Playwright-dən salam!');

  // Fayl daxiletməsini inject edin (TestMarket register səhifəsindəki yoxdur)
  await page.evaluate(() => {
    const input = document.createElement('input');
    input.type = 'file';
    input.id = 'test-file-upload';
    document.body.appendChild(input);
  });

  await page.locator('#test-file-upload').setInputFiles(testFile);

  const files = await page.locator('#test-file-upload')
    .evaluate((el: HTMLInputElement) => Array.from(el.files!).map(f => f.name));
  expect(files).toContain('test-upload.txt');

  fs.unlinkSync(testFile);
});

test('Buffer ilə', async ({ page }) => {
  await page.goto('/auth/register');

  await page.evaluate(() => {
    const input = document.createElement('input');
    input.type = 'file';
    input.id = 'test-buffer-upload';
    document.body.appendChild(input);
  });

  await page.locator('#test-buffer-upload').setInputFiles({
    name: 'data.csv',
    mimeType: 'text/csv',
    buffer: Buffer.from('id,name,price\n1,Widget,9.99\n2,Gadget,19.99'),
  });

  const fileName = await page.locator('#test-buffer-upload')
    .evaluate((el: HTMLInputElement) => el.files![0].name);
  expect(fileName).toBe('data.csv');
});

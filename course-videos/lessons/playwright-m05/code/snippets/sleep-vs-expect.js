// ANTİ-PATTERN — heç vaxt belə etməyin
await page.click('#submit');
await page.waitForTimeout(3000); // səhifənin 3 saniyədə yüklənəcəyini ümid edir
const text = await page.locator('h1').textContent();
expect(text).toContain('Təsdiqləndi');

// DÜZGÜN — faktiki şərti gözləyir
await page.click('#submit');
await expect(page.locator('h1')).toContainText('Təsdiqləndi');

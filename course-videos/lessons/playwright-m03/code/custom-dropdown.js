// <select> deyil: <div>, <ul>, <li> ilə qurulub
// 1. Açmaq üçün klik
await page.locator('.dropdown-trigger').click();

// 2. Menyunun görünməsini gözlə (animasiya ola bilər)
await page.locator('.dropdown-menu').waitFor({ state: 'visible' });

// 3. Seçimə klik
await page.locator('.dropdown-option:has-text("Option Name")').click();

// Heç vaxt: await page.waitForTimeout(1000);

// Niyyəti aydındır: .click() əvəzinə .check()
await page.getByLabel('Remember me').check();
await page.getByLabel('Subscribe to newsletter').uncheck();

// Vəziyyətdən asılı olmayaraq konkret dəyər
await page.getByLabel('Terms and conditions').setChecked(true);

// Radio: eyni name, seçdiyini check et
await page.getByLabel('Express Shipping').check();
await expect(page.getByLabel('Express Shipping')).toBeChecked();

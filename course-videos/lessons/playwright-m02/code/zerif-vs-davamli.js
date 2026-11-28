// Zərif: dizayner layout-u dəyişəndə CSS class dəyişir
page.locator('.btn.btn-primary.mt-2').click();
// Zərif: bir sarıcı <div> əlavə edildikdə sınır
page.locator('div > div > form > button').click();

// Davamlı: köməkçi texnologiyanın səhifəni necə gördüyünə uyğundur
page.getByRole('button', { name: 'Log In' }).click();
// Davamlı: <label> əlaqəsinə bağlıdır
page.getByLabel('Email').fill('user@test.io');
// Davamlı: açıq-aşkar, yalnız sən dəyişəndə dəyişir
page.getByTestId('submit-btn').click();

const fakePage = {
  goto: (url: string) => new Promise<void>(r =>
    setTimeout(() => { console.log(`Keçildi: ${url}`); r(); }, 50)),
  fill: (selector: string, value: string) => new Promise<void>(r =>
    setTimeout(() => { console.log(`${selector} dolduruldu: ${value}`); r(); }, 50)),
  click: (selector: string) => new Promise<void>(r =>
    setTimeout(() => { console.log(`Klik edildi: ${selector}`); r(); }, 50)),
  waitForSelector: (selector: string) => new Promise<void>(r =>
    setTimeout(() => { console.log(`Gözlənildi: ${selector}`); r(); }, 50)),
  screenshot: () => new Promise<void>(r =>
    setTimeout(() => { console.log('Ekran görüntüsü alındı'); r(); }, 50)),
};

async function runTest() {
  console.log('Test başlayır...');

  fakePage.goto('/auth/login');
  console.log('Login səhifəsinə keçildi');

  fakePage.waitForSelector('#email');
  fakePage.fill('#email', 'customer@test.io');
  fakePage.fill('#password', 'customer123');
  fakePage.click('button[type="submit"]');

  console.log('Login formu göndərildi');
  fakePage.screenshot();

  console.log('Test tamamlandı!');
}

runTest();

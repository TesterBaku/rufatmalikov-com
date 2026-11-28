retries: 2,      // uğursuz testləri ən çox 3 dəfə işlət (1 orijinal + 2 yenidən cəhd)
workers: '50%',  // mövcud CPU nüvələrinin yarısı
fullyParallel: true,

test('yavaş inteqrasiya testi', async ({ page }) => {
  test.setTimeout(120_000); // yalnız bu test üçün vaxt aşımını uzadın
  // ...
});

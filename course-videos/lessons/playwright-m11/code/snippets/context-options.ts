const context = await browser.newContext({
  ...devices['iPhone 13'],
  locale: 'az-AZ',
  timezoneId: 'Asia/Baku',
  geolocation: { latitude: 40.4093, longitude: 49.8671 }, // Bakı
  permissions: ['geolocation'],
});

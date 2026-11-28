const { test } = require('../../fixtures/auth.fixture');
const ProfilePage = require('../../pages/ProfilePage');

test('müştəri adını yeniləyir', async ({ customerPage }) => {
  const profile = new ProfilePage(customerPage);
  await profile.goto();
  await profile.updateName('Aysel Məmmədova');
  await profile.assertNameUpdated('Aysel Məmmədova');
});

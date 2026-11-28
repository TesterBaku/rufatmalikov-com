// dotenv-i simulyasiya edirik
process.env.BASE_URL = 'http://localhost:3000';
process.env.ADMIN_EMAIL = 'admin@test.io';
process.env.ADMIN_PASSWORD = 'admin123';
process.env.CI = 'true';

function getConfig() {
  const baseUrl = process.env.BASE_URL ?? 'http://localhost:3000';

  const adminEmail = process.env.ADMIN_EMAIL;
  if (!adminEmail) throw new Error('ADMIN_EMAIL is required');

  const adminPassword = process.env.ADMIN_PASSWORD;
  if (!adminPassword) throw new Error('ADMIN_PASSWORD is required');

  const isCI = process.env.CI === 'true';

  return { baseUrl, adminEmail, adminPassword, isCI };
}

console.log(getConfig());

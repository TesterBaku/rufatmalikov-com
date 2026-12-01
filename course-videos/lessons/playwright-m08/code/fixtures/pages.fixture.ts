// fixtures/pages.fixture.ts
import { test as base } from '@playwright/test';
import { faker } from '@faker-js/faker';
import { LoginPage } from '../pages/LoginPage';
import { ProductsPage } from '../pages/ProductsPage';
import { CartPage } from '../pages/CartPage';

type PageFixtures = {
  loginPage: LoginPage;
  productsPage: ProductsPage;
  cartPage: CartPage;
  freshCustomer: { name: string; email: string; password: string };
};

export const test = base.extend<PageFixtures>({
  loginPage: async ({ page }, use) => {
    await use(new LoginPage(page));
  },
  productsPage: async ({ page }, use) => {
    await use(new ProductsPage(page));
  },
  cartPage: async ({ page }, use) => {
    await use(new CartPage(page));
  },
  // Hər test üçün tamamilə yeni müştəri: öz, boş səbəti olur
  freshCustomer: async ({ page }, use) => {
    const customer = {
      name: faker.person.fullName(),
      email: `user.${faker.string.uuid()}@example.com`, // UUID: heç vaxt təkrarlanmır
      password: faker.internet.password({ length: 12 }),
    };
    await page.goto('/auth/register');
    await page.locator('#name').fill(customer.name);
    await page.locator('#email').fill(customer.email);
    await page.locator('#password').fill(customer.password);
    await page.locator('button[type="submit"]').click();
    // Qeydiyyat müştərini dərhal daxil edir
    await page.locator('.flash-success').waitFor();
    await use(customer);
  },
});

export { expect } from '@playwright/test';

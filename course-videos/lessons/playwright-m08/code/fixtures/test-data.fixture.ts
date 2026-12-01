// fixtures/test-data.fixture.ts
import { test as base } from '@playwright/test';
import { faker } from '@faker-js/faker';

type User = { email: string; password: string; name: string };
type Product = { name: string; price: number; category: string };

type TestDataFixtures = {
  newUser: () => User;
  newProduct: () => Product;
};

export const test = base.extend<TestDataFixtures>({
  newUser: async ({}, use) => {
    const factory = (): User => ({
      email: `user.${faker.string.uuid()}@example.com`, // UUID: hər işlətmədə unikal
      password: faker.internet.password({ length: 12 }),
      name: faker.person.fullName(),
    });
    await use(factory);
  },

  newProduct: async ({}, use) => {
    const factory = (): Product => ({
      name: faker.commerce.productName(),
      price: parseFloat(faker.commerce.price({ min: 5, max: 200 })),
      category: faker.commerce.department(),
    });
    await use(factory);
  },
});

export { expect } from '@playwright/test';

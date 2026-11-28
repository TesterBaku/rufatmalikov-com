const validCustomer = {
  email: 'customer@test.io',
  password: 'customer123',
  role: 'customer',
};

const products = [
  { name: 'Siçan', price: 9.99, category: 'aksesuarlar' },
  { name: 'Klaviatura', price: 29.99, category: 'aksesuarlar' },
  { name: 'Monitor', price: 199.99, category: 'displeylər' },
];

const validAdmin = { ...validCustomer, email: 'admin@test.io', role: 'admin' };
const accessoryNames = products
  .filter(p => p.category === 'aksesuarlar')
  .map(p => p.name);
const { email, role } = validAdmin;

console.log('Admin:', validAdmin);
console.log('Aksesuarlar:', accessoryNames);
console.log('Destructure:', email, role);

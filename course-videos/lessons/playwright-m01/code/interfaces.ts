interface User {
  email: string;
  password: string;
  role: 'admin' | 'customer';  // union type — yalnız bu iki dəyər
}

interface ShippingDetails {
  name: string;
  address: string;
  city: string;
  zip: string;
  country?: string;  // istəyə bağlı — undefined ola bilər
}

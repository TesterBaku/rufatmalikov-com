const baseURL = 'http://localhost:3000';

const TIMEOUT = 30000;
const TIMEOUT_EXTENDED = 50000;  // TIMEOUT-u yenidən mənimsətmək əvəzinə yeni dəyişən

let user = { email: 'test@test.io', role: 'admin' };
user = { email: 'admin@test.io', role: 'admin' };  // `let` buna icazə verir

if (true) {
  let message = 'Salam!';
  console.log(message);  // scope-da olsun deyə blokun içinə köçürüldü
}

console.log('Tapşırıq 1 tamamlandı');

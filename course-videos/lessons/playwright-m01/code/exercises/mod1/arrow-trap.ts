const formatPrice = (price: number): string => `$${price.toFixed(2)}`;

const double = (x: number) => x * 2;           // gizli return
const triple = (x: number) => { x * 3 };       // XƏTA: return yoxdur

const makeUserBad = (role: string) => { email: role };    // XƏTA: gövdə kimi oxunur
const makeUser = (role: string) => ({ email: role });     // OK: mötərizə → obyekt

console.log(formatPrice(19.99));
console.log(double(4), triple(4));
console.log(makeUserBad('admin'), makeUser('admin'));

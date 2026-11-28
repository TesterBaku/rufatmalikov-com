const url = 'http://localhost:3000/login';
const message = `Keçildi: ${url}`;
console.log(message);
console.log('Keçildi: ${url}');      // tək dırnaq — olduğu kimi qalır

console.log(url.includes('/login'));  // bu mətni ehtiva edir?
console.log(url.startsWith('http'));
console.log(url.endsWith('.com'));
console.log('  Submit  '.trim());     // ətrafdakı boşluqları silir
console.log('LOGIN'.toLowerCase());   // registri normallaşdır

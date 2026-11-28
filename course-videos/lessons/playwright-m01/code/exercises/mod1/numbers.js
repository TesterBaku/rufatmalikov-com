// Xalis JavaScript davranışı (TypeScript tipləri yoxdur)
console.log('5' - 3);             // JS string-i rəqəmə çevirir
console.log('5' + 3);             // JS 3-ü string-ə çevirir — tələ!

console.log(Number('5') + 3);     // açıq çevirmə
console.log(parseInt('5', 10));

console.log('5' === 5);           // ciddi bərabərlik
console.log('5' == 5);            // tip çevrilməsi — bundan qaçın

const log = (label: string) =>
  new Promise<void>(r => setTimeout(() => { console.log(label); r(); }, 50));

async function demo() {
  log('first');             // XƏTA: await edilmir
  console.log('second');    // "first" bitmədən işləyir!
  await log('third');       // OK: await edilir
  console.log('fourth');    // "third"-ü gözləyir
}
demo();

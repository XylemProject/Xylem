// xylem:job xylem:math.noise1
// xylem:function noise1_js

function noise1_js(x) {
  const i = Math.floor(x);
  const f = x - i;
  // Python ints are arbitrary precision: hash the lattice with BigInt.
  const bi = BigInt(i);
  const a = Number((bi * 1103515245n + 12345n) & 0x7FFFFFFFn) / 0x7FFFFFFF;
  const b = Number(((bi + 1n) * 1103515245n + 12345n) & 0x7FFFFFFFn) / 0x7FFFFFFF;
  const u = f * f * (3 - 2 * f);
  return a + (b - a) * u;
}

module.exports = { noise1_js };

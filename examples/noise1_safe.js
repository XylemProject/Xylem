// xylem:job xylem:math.noise1_safe
// xylem:function noise1_safe_js

function noise1_safe_js(x) {
  if (!(Number.isFinite(x))) return null;
  const i = Math.floor(x);
  const f = x - i;
  // Python ints are arbitrary precision: hash the lattice with BigInt.
  const bi = BigInt(i);
  const a = Number((bi * 1103515245n + 12345n) & 0x7FFFFFFFn) / 0x7FFFFFFF;
  const b = Number(((bi + 1n) * 1103515245n + 12345n) & 0x7FFFFFFFn) / 0x7FFFFFFF;
  const u = f * f * (3 - 2 * f);
  return a + (b - a) * u;
}

module.exports = { noise1_safe_js };

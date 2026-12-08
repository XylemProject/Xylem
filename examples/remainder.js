// xylem:job xylem:math.remainder
// xylem:function remainder_js

function _remainder(x, y) {
  // math.remainder for finite x and nonzero finite y, as CPython m_remainder.
  const absx = Math.abs(x);
  const absy = Math.abs(y);
  const m = absx % absy;
  const c = absy - m;
  let r;
  if (m < c) r = m;
  else if (m > c) r = -c;
  else r = m - 2.0 * ((0.5 * (absx - m)) % absy);
  return ((x < 0 || Object.is(x, -0)) ? -1.0 : 1.0) * r;
}

function remainder_js(x, y) {
  if (!(Number.isFinite(x) && Number.isFinite(y)) || y === 0) return null;
  return _remainder(x, y);
}

module.exports = { remainder_js };

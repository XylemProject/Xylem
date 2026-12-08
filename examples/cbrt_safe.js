// xylem:job xylem:math.cbrt_safe
// xylem:function cbrt_safe_js

function _copysign(x, y) {
  const ax = Math.abs(x);
  return (y < 0 || Object.is(y, -0)) ? -ax : ax;
}

function cbrt_safe_js(x) {
  if (!(Number.isFinite(x))) return null;
  return _copysign(Math.abs(x) ** (1 / 3), x);
}

module.exports = { cbrt_safe_js };

// xylem:job xylem:math.cbrt
// xylem:function cbrt_js

function _copysign(x, y) {
  const ax = Math.abs(x);
  return (y < 0 || Object.is(y, -0)) ? -ax : ax;
}

function cbrt_js(x) {
  return _copysign(Math.abs(x) ** (1 / 3), x);
}

module.exports = { cbrt_js };

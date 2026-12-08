// xylem:job xylem:math.triangle
// xylem:function triangle_js

function _pymod(a, b) {
  // Python float %: the result takes the sign of the divisor.
  let m = a % b;
  if (m !== 0) {
    if ((b < 0) !== (m < 0)) m += b;
  } else {
    m = b < 0 ? -0 : 0;
  }
  return m;
}

function triangle_js(x) {
  return Math.abs(_pymod(x, 2) - 1);
}

module.exports = { triangle_js };

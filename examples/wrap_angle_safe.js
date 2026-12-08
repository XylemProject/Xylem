// xylem:job xylem:math.wrap_angle_safe
// xylem:function wrap_angle_safe_js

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

function wrap_angle_safe_js(a) {
  if (!(Number.isFinite(a))) return null;
  return _pymod(a + Math.PI, 2 * Math.PI) - Math.PI;
}

module.exports = { wrap_angle_safe_js };

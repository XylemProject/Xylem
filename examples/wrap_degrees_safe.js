// xylem:job xylem:math.wrap_degrees_safe
// xylem:function wrap_degrees_safe_js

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

function wrap_degrees_safe_js(d) {
  if (!(Number.isFinite(d))) return null;
  return _pymod(d + 180, 360) - 180;
}

module.exports = { wrap_degrees_safe_js };

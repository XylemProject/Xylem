// xylem:job xylem:math.triangle_wave_safe
// xylem:function triangle_wave_safe_js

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

function triangle_wave_safe_js(x) {
  if (!(Number.isFinite(x))) return null;
  return 1 - Math.abs(2 * _pymod(x, 1) - 1);
}

module.exports = { triangle_wave_safe_js };

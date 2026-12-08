// xylem:job xylem:math.square_wave_safe
// xylem:function square_wave_safe_js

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

function square_wave_safe_js(x) {
  if (!(Number.isFinite(x))) return null;
  return _pymod(x, 2) < 1 ? 1 : 0;
}

module.exports = { square_wave_safe_js };

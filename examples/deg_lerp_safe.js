// xylem:job xylem:math.deg_lerp_safe
// xylem:function deg_lerp_safe_js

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

function deg_lerp_safe_js(a, b, t) {
  if (!(Number.isFinite(a) && Number.isFinite(b) && Number.isFinite(t))) return null;
  const d = _pymod(b - a + 180, 360) - 180;
  return a + d * t;
}

module.exports = { deg_lerp_safe_js };

// xylem:job xylem:math.clamp_angle_safe
// xylem:function clamp_angle_safe_js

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

function clamp_angle_safe_js(a, lo, hi) {
  if (!(Number.isFinite(a) && Number.isFinite(lo) && Number.isFinite(hi))) return null;
  const span = _pymod(hi - lo, 360);
  const off = _pymod(a - lo, 360);
  if (off <= span) return _pymod(lo + off, 360);
  if (off - span <= 360 - off) return _pymod(hi, 360);
  return _pymod(lo, 360);
}

module.exports = { clamp_angle_safe_js };

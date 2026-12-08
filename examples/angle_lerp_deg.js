// xylem:job xylem:math.angle_lerp_deg
// xylem:function angle_lerp_deg_js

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

function angle_lerp_deg_js(a, b, t) {
  const diff = _pymod(b - a + 180, 360) - 180;
  return _pymod(a + diff * t, 360);
}

module.exports = { angle_lerp_deg_js };

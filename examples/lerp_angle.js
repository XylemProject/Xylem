// xylem:job xylem:math.lerp_angle
// xylem:function lerp_angle_js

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

function lerp_angle_js(a, b, t) {
  const d = _pymod(b - a + Math.PI, 2 * Math.PI) - Math.PI;
  return a + d * t;
}

module.exports = { lerp_angle_js };

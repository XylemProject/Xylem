// xylem:job xylem:math.angle_diff
// xylem:function angle_diff_js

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

function angle_diff_js(a, b) {
  return _pymod(b - a + Math.PI, 2 * Math.PI) - Math.PI;
}

module.exports = { angle_diff_js };

// xylem:job xylem:math.rad_norm
// xylem:function rad_norm_js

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

function rad_norm_js(r) {
  return _pymod(r, 2 * Math.PI);
}

module.exports = { rad_norm_js };

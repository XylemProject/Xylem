// xylem:job xylem:math.deg_norm
// xylem:function deg_norm_js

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

function deg_norm_js(d) {
  return _pymod(d, 360);
}

module.exports = { deg_norm_js };

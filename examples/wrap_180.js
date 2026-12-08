// xylem:job xylem:math.wrap_180
// xylem:function wrap_180_js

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

function wrap_180_js(d) {
  let r = _pymod(d, 360);
  if (r > 180) r -= 360;
  return r;
}

module.exports = { wrap_180_js };

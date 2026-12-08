// xylem:job xylem:math.even
// xylem:function even_js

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

function even_js(x) {
  return _pymod(x, 2) === 0;
}

module.exports = { even_js };

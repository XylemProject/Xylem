// xylem:job xylem:math.mod
// xylem:function mod_js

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

function mod_js(x, y) {
  return _pymod(x, y);
}

module.exports = { mod_js };

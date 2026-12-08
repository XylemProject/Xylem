// xylem:job xylem:math.wrap_value
// xylem:function wrap_value_js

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

function wrap_value_js(value, low, high) {
  const span = high - low;
  if (span === 0) return low;
  const offset = value - low;
  return low + _pymod(offset, span);
}

module.exports = { wrap_value_js };

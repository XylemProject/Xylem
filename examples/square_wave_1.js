// xylem:job xylem:math.square_wave_1
// xylem:function square_wave_1_js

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

function square_wave_1_js(x) {
  return _pymod(x, 1) < 0.5 ? 1 : 0;
}

module.exports = { square_wave_1_js };

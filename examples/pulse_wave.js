// xylem:job xylem:math.pulse_wave
// xylem:function pulse_wave_js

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

function pulse_wave_js(x, duty) {
  if (duty <= 0 || duty >= 1) return null;
  return _pymod(x, 1) < duty ? 1 : 0;
}

module.exports = { pulse_wave_js };

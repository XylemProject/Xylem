// xylem:job xylem:math.pulse
// xylem:function pulse_js

function pulse_js(x, low, high) {
  return low <= x && x <= high ? 1 : 0;
}

module.exports = { pulse_js };

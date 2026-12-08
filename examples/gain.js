// xylem:job xylem:math.gain
// xylem:function gain_js

function gain_js(x) {
  return x < 0.5 ? 0.5 * (2 * x) ** 0.5 : 1 - 0.5 * (2 * (1 - x)) ** 0.5;
}

module.exports = { gain_js };

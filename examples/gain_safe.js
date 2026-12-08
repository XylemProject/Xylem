// xylem:job xylem:math.gain_safe
// xylem:function gain_safe_js

function gain_safe_js(x) {
  if (!(Number.isFinite(x))) return null;
  return x < 0.5 ? 0.5 * (2 * x) ** 0.5 : 1 - 0.5 * (2 * (1 - x)) ** 0.5;
}

module.exports = { gain_safe_js };

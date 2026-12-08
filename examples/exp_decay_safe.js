// xylem:job xylem:math.exp_decay_safe
// xylem:function exp_decay_safe_js

function exp_decay_safe_js(value, rate, t) {
  if (!(Number.isFinite(value) && Number.isFinite(rate) && Number.isFinite(t))) return null;
  if (t < 0) return null;
  return value * Math.exp(-rate * t);
}

module.exports = { exp_decay_safe_js };

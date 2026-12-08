// xylem:job xylem:math.damp_safe
// xylem:function damp_safe_js

function damp_safe_js(current, target, rate, dt) {
  if (!(Number.isFinite(current) && Number.isFinite(target) && Number.isFinite(rate) && Number.isFinite(dt))) return null;
  if (dt <= 0) return null;
  return current + (target - current) * (1 - Math.exp(-rate * dt));
}

module.exports = { damp_safe_js };

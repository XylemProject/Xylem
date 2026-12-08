// xylem:job xylem:math.damp
// xylem:function damp_js

function damp_js(current, target, rate, dt) {
  return current + (target - current) * (1 - Math.exp(-rate * dt));
}

module.exports = { damp_js };

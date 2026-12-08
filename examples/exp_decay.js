// xylem:job xylem:math.exp_decay
// xylem:function exp_decay_js

function exp_decay_js(value, rate, t) {
  return value * Math.exp(-rate * t);
}

module.exports = { exp_decay_js };

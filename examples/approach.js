// xylem:job xylem:math.approach
// xylem:function approach_js

function approach_js(current, target, step) {
  if (step < 0) step = -step;
  if (current < target) {
    const next_value = current + step;
    if (next_value > target) return target;
    return next_value;
  }
  const next_value = current - step;
  if (next_value < target) return target;
  return next_value;
}

module.exports = { approach_js };

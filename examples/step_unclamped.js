// xylem:job xylem:math.step_unclamped
// xylem:function step_unclamped_js

function step_unclamped_js(edge, x, width) {
  if (width <= 0) return null;
  return (x - edge) / width + 0.5;
}

module.exports = { step_unclamped_js };

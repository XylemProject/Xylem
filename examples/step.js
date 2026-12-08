// xylem:job xylem:math.step
// xylem:function step_js

function step_js(edge, x) {
  if (x < edge) return 0;
  return 1;
}

module.exports = { step_js };

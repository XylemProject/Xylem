// xylem:job xylem:math.smootherstep_unclamped
// xylem:function smootherstep_unclamped_js

function smootherstep_unclamped_js(edge0, edge1, x) {
  if (edge0 === edge1) return null;
  const t = (x - edge0) / (edge1 - edge0);
  return t * t * t * (t * (t * 6 - 15) + 10);
}

module.exports = { smootherstep_unclamped_js };

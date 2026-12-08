// xylem:job xylem:math.smoothstep_unclamped
// xylem:function smoothstep_unclamped_js

function smoothstep_unclamped_js(edge0, edge1, x) {
  if (edge0 === edge1) return null;
  const t = (x - edge0) / (edge1 - edge0);
  return t * t * (3 - 2 * t);
}

module.exports = { smoothstep_unclamped_js };

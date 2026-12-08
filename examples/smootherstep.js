// xylem:job xylem:math.smootherstep
// xylem:function smootherstep_js

function smootherstep_js(edge0, edge1, x) {
  const t = (x - edge0) / (edge1 - edge0);
  return 0 <= t && t <= 1 ? t * t * t * (t * (t * 6 - 15) + 10) : t < 0 ? 0 : 1;
}

module.exports = { smootherstep_js };

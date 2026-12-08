// xylem:job xylem:math.approx_equal
// xylem:function approx_equal_js

function approx_equal_js(x, y, eps) {
  if (!(Number.isFinite(x) && Number.isFinite(y) && Number.isFinite(eps)) || eps < 0) return null;
  return Math.abs(x - y) <= eps;
}

module.exports = { approx_equal_js };

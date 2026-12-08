// xylem:job xylem:math.chebyshev_safe
// xylem:function chebyshev_safe_js

function _pymax(a, b) {
  // Python max(a, b): keeps a unless b is strictly greater.
  return b > a ? b : a;
}

function chebyshev_safe_js(x1, y1, x2, y2) {
  if (x1 == null || y1 == null || x2 == null || y2 == null) return null;
  if (!(Number.isFinite(x1) && Number.isFinite(y1) && Number.isFinite(x2) && Number.isFinite(y2))) return null;
  return _pymax(Math.abs(x2 - x1), Math.abs(y2 - y1));
}

module.exports = { chebyshev_safe_js };

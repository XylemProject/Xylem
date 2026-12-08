// xylem:job xylem:math.manhattan_safe
// xylem:function manhattan_safe_js

function manhattan_safe_js(x1, y1, x2, y2) {
  if (x1 == null || y1 == null || x2 == null || y2 == null) return null;
  if (!(Number.isFinite(x1) && Number.isFinite(y1) && Number.isFinite(x2) && Number.isFinite(y2))) return null;
  return Math.abs(x2 - x1) + Math.abs(y2 - y1);
}

module.exports = { manhattan_safe_js };

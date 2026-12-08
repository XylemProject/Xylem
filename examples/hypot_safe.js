// xylem:job xylem:math.hypot_safe
// xylem:function hypot_safe_js

function hypot_safe_js(a, b) {
  if (a == null || b == null) return null;
  if (!(Number.isFinite(a) && Number.isFinite(b))) return null;
  return Math.hypot(a, b);
}

module.exports = { hypot_safe_js };

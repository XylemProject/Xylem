// xylem:job xylem:math.hypot3_safe
// xylem:function hypot3_safe_js

function hypot3_safe_js(a, b, c) {
  if (a == null || b == null || c == null) return null;
  if (!(Number.isFinite(a) && Number.isFinite(b) && Number.isFinite(c))) return null;
  return Math.sqrt(a * a + b * b + c * c);
}

module.exports = { hypot3_safe_js };

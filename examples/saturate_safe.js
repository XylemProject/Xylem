// xylem:job xylem:math.saturate_safe
// xylem:function saturate_safe_js

function saturate_safe_js(value) {
  if (!(Number.isFinite(value))) return null;
  if (value < 0) return 0;
  if (value > 1) return 1;
  return value;
}

module.exports = { saturate_safe_js };

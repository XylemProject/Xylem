// xylem:job xylem:math.log2_safe
// xylem:function log2_safe_js

function log2_safe_js(x) {
  if (!Number.isFinite(x) || x <= 0) return null;
  return Math.log2(x);
}

module.exports = { log2_safe_js };

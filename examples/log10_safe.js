// xylem:job xylem:math.log10_safe
// xylem:function log10_safe_js

function log10_safe_js(x) {
  if (!Number.isFinite(x) || x <= 0) return null;
  return Math.log10(x);
}

module.exports = { log10_safe_js };

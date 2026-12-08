// xylem:job xylem:math.log_safe
// xylem:function log_safe_js

function log_safe_js(x) {
  if (!Number.isFinite(x) || x <= 0) return null;
  return Math.log(x);
}

module.exports = { log_safe_js };

// xylem:job xylem:math.log1p
// xylem:function log1p_js

function log1p_js(x) {
  if (!Number.isFinite(x) || x <= -1) return null;
  return Math.log1p(x);
}

module.exports = { log1p_js };

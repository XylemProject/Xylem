// xylem:job xylem:math.log10
// xylem:function log10_js

function log10_js(x) {
  if (x <= 0) return null;
  return Math.log10(x);
}

module.exports = { log10_js };

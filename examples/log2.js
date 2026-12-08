// xylem:job xylem:math.log2
// xylem:function log2_js

function log2_js(x) {
  if (x <= 0) return null;
  return Math.log2(x);
}

module.exports = { log2_js };

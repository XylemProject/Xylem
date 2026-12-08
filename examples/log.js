// xylem:job xylem:math.log
// xylem:function log_js

function log_js(x) {
  if (x <= 0) return null;
  return Math.log(x);
}

module.exports = { log_js };

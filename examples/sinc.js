// xylem:job xylem:math.sinc
// xylem:function sinc_js

function sinc_js(x) {
  if (!(Number.isFinite(x))) return null;
  if (x === 0) return 1.0;
  return Math.sin(x) / x;
}

module.exports = { sinc_js };

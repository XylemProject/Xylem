// xylem:job xylem:math.expm1
// xylem:function expm1_js

function expm1_js(x) {
  if (!(Number.isFinite(x))) return null;
  return Math.expm1(x);
}

module.exports = { expm1_js };

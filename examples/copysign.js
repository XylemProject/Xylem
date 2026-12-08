// xylem:job xylem:math.copysign
// xylem:function copysign_js

function copysign_js(x, y) {
  if (!(Number.isFinite(x) && Number.isFinite(y))) return null;
  if (y < 0) return -Math.abs(x);
  return Math.abs(x);
}

module.exports = { copysign_js };

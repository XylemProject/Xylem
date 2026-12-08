// xylem:job xylem:math.smooth_min
// xylem:function smooth_min_js

function _pymax(a, b) {
  // Python max(a, b): keeps a unless b is strictly greater.
  return b > a ? b : a;
}

function _pymin(a, b) {
  // Python min(a, b): keeps a unless b is strictly smaller.
  return b < a ? b : a;
}

function smooth_min_js(a, b, k) {
  if (k <= 0) return _pymin(a, b);
  const h = _pymax(k - Math.abs(a - b), 0) / k;
  return _pymin(a, b) - h * h * k * 0.25;
}

module.exports = { smooth_min_js };

// xylem:job xylem:math.smooth_max
// xylem:function smooth_max_js

function _pymax(a, b) {
  // Python max(a, b): keeps a unless b is strictly greater.
  return b > a ? b : a;
}

function smooth_max_js(a, b, k) {
  if (k <= 0) return _pymax(a, b);
  const h = _pymax(k - Math.abs(a - b), 0) / k;
  return _pymax(a, b) + h * h * k * 0.25;
}

module.exports = { smooth_max_js };

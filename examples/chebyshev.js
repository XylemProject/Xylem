// xylem:job xylem:math.chebyshev
// xylem:function chebyshev_js

function _pymax(a, b) {
  // Python max(a, b): keeps a unless b is strictly greater.
  return b > a ? b : a;
}

function chebyshev_js(x1, y1, x2, y2) {
  return _pymax(Math.abs(x2 - x1), Math.abs(y2 - y1));
}

module.exports = { chebyshev_js };

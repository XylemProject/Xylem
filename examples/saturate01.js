// xylem:job xylem:math.saturate01
// xylem:function saturate01_js

function _pymax(a, b) {
  // Python max(a, b): keeps a unless b is strictly greater.
  return b > a ? b : a;
}

function _pymin(a, b) {
  // Python min(a, b): keeps a unless b is strictly smaller.
  return b < a ? b : a;
}

function saturate01_js(x) {
  return _pymin(1, _pymax(0, x));
}

module.exports = { saturate01_js };

// xylem:job xylem:math.asin_deg
// xylem:function asin_deg_js

function _degrees(x) {
  // math.degrees: x * (180 / pi).
  return x * (180.0 / Math.PI);
}

function asin_deg_js(x) {
  if (x < -1 || x > 1) return null;
  return _degrees(Math.asin(x));
}

module.exports = { asin_deg_js };

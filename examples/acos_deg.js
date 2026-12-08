// xylem:job xylem:math.acos_deg
// xylem:function acos_deg_js

function _degrees(x) {
  // math.degrees: x * (180 / pi).
  return x * (180.0 / Math.PI);
}

function acos_deg_js(x) {
  if (x < -1 || x > 1) return null;
  return _degrees(Math.acos(x));
}

module.exports = { acos_deg_js };

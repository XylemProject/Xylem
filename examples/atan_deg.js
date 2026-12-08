// xylem:job xylem:math.atan_deg
// xylem:function atan_deg_js

function _degrees(x) {
  // math.degrees: x * (180 / pi).
  return x * (180.0 / Math.PI);
}

function atan_deg_js(x) {
  if (!(Number.isFinite(x))) return null;
  return _degrees(Math.atan(x));
}

module.exports = { atan_deg_js };

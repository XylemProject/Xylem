// xylem:job xylem:math.hypot_deg
// xylem:function hypot_deg_js

function _degrees(x) {
  // math.degrees: x * (180 / pi).
  return x * (180.0 / Math.PI);
}

function hypot_deg_js(a, b) {
  const h = Math.hypot(a, b);
  if (h === 0) return null;
  return _degrees(Math.asin(a / h));
}

module.exports = { hypot_deg_js };

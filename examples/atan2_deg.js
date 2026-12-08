// xylem:job xylem:math.atan2_deg
// xylem:function atan2_deg_js

function _degrees(x) {
  // math.degrees: x * (180 / pi).
  return x * (180.0 / Math.PI);
}

function atan2_deg_js(y, x) {
  let r = _degrees(Math.atan2(y, x));
  if (r <= -180) r += 360;
  return r;
}

module.exports = { atan2_deg_js };

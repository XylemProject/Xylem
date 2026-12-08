// xylem:job xylem:math.sin_deg
// xylem:function sin_deg_js

function _radians(x) {
  // math.radians: x * (pi / 180).
  return x * (Math.PI / 180.0);
}

function sin_deg_js(d) {
  return Math.sin(_radians(d));
}

module.exports = { sin_deg_js };

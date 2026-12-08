// xylem:job xylem:math.cos_deg
// xylem:function cos_deg_js

function _radians(x) {
  // math.radians: x * (pi / 180).
  return x * (Math.PI / 180.0);
}

function cos_deg_js(d) {
  return Math.cos(_radians(d));
}

module.exports = { cos_deg_js };

// xylem:job xylem:math.radians
// xylem:function radians_js

function _radians(x) {
  // math.radians: x * (pi / 180).
  return x * (Math.PI / 180.0);
}

function radians_js(d) {
  return _radians(d);
}

module.exports = { radians_js };

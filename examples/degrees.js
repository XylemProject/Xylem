// xylem:job xylem:math.degrees
// xylem:function degrees_js

function _degrees(x) {
  // math.degrees: x * (180 / pi).
  return x * (180.0 / Math.PI);
}

function degrees_js(r) {
  return _degrees(r);
}

module.exports = { degrees_js };

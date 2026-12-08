// xylem:job xylem:math.clamp01
// xylem:function clamp01_js

function clamp01_js(x) {
  return x < 0 ? 0 : x > 1 ? 1 : x;
}

module.exports = { clamp01_js };

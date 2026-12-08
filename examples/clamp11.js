// xylem:job xylem:math.clamp11
// xylem:function clamp11_js

function clamp11_js(x) {
  return x < -1 ? -1 : x > 1 ? 1 : x;
}

module.exports = { clamp11_js };

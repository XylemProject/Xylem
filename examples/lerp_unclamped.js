// xylem:job xylem:math.lerp_unclamped
// xylem:function lerp_unclamped_js

function lerp_unclamped_js(a, b, t) {
  return a + (b - a) * t;
}

module.exports = { lerp_unclamped_js };

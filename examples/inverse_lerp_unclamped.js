// xylem:job xylem:math.inverse_lerp_unclamped
// xylem:function inverse_lerp_unclamped_js

function inverse_lerp_unclamped_js(a, b, x) {
  if (a === b) return null;
  return (x - a) / (b - a);
}

module.exports = { inverse_lerp_unclamped_js };

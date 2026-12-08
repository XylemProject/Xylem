// xylem:job xylem:math.inverse_lerp_safe
// xylem:function inverse_lerp_safe_js

function inverse_lerp_safe_js(a, b, x) {
  if (!(Number.isFinite(a) && Number.isFinite(b) && Number.isFinite(x))) return null;
  if (a === b) return null;
  return (x - a) / (b - a);
}

module.exports = { inverse_lerp_safe_js };

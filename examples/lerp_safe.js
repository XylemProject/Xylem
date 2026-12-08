// xylem:job xylem:math.lerp_safe
// xylem:function lerp_safe_js

function lerp_safe_js(start, end, t) {
  if (!(Number.isFinite(start) && Number.isFinite(end) && Number.isFinite(t))) return null;
  return start + (end - start) * t;
}

module.exports = { lerp_safe_js };

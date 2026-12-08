// xylem:job xylem:math.remap_safe
// xylem:function remap_safe_js

function remap_safe_js(x, in_min, in_max, out_min, out_max) {
  if (!(Number.isFinite(x) && Number.isFinite(in_min) && Number.isFinite(in_max) && Number.isFinite(out_min) && Number.isFinite(out_max))) return null;
  if (in_min === in_max) return null;
  return out_min + (out_max - out_min) * (x - in_min) / (in_max - in_min);
}

module.exports = { remap_safe_js };

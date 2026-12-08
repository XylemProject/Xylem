// xylem:job xylem:math.remap_unclamped
// xylem:function remap_unclamped_js

function remap_unclamped_js(x, in_min, in_max, out_min, out_max) {
  if (in_min === in_max) return null;
  return out_min + (out_max - out_min) * (x - in_min) / (in_max - in_min);
}

module.exports = { remap_unclamped_js };

// xylem:job xylem:math.map_range
// xylem:function map_range_js

function map_range_js(value, in_min, in_max, out_min, out_max) {
  if (in_max === in_min) return out_min;
  const t = (value - in_min) / (in_max - in_min);
  return out_min + (out_max - out_min) * t;
}

module.exports = { map_range_js };

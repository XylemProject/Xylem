// xylem:job xylem:math.remap
// xylem:function remap_js

function remap_js(x, in_min, in_max, out_min, out_max) {
  return (x - in_min) / (in_max - in_min) * (out_max - out_min) + out_min;
}

module.exports = { remap_js };

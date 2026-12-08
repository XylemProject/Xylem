// xylem:job xylem:math.cross_3d
// xylem:function cross_3d_js

function cross_3d_js(x1, y1, z1, x2, y2, z2) {
  return [y1 * z2 - z1 * y2, z1 * x2 - x1 * z2, x1 * y2 - y1 * x2];
}

module.exports = { cross_3d_js };

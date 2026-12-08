// xylem:job xylem:math.angle_between_3d
// xylem:function angle_between_3d_js

function angle_between_3d_js(x1, y1, z1, x2, y2, z2) {
  const cx = y1 * z2 - z1 * y2;
  const cy = z1 * x2 - x1 * z2;
  const cz = x1 * y2 - y1 * x2;
  return Math.atan2(Math.sqrt(cx * cx + cy * cy + cz * cz), x1 * x2 + y1 * y2 + z1 * z2);
}

module.exports = { angle_between_3d_js };

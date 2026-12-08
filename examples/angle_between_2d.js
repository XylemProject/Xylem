// xylem:job xylem:math.angle_between_2d
// xylem:function angle_between_2d_js

function angle_between_2d_js(x1, y1, x2, y2) {
  return Math.atan2(Math.abs(x1 * y2 - y1 * x2), x1 * x2 + y1 * y2);
}

module.exports = { angle_between_2d_js };

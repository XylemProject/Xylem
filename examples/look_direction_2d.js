// xylem:job xylem:math.look_direction_2d
// xylem:function look_direction_2d_js

function look_direction_2d_js(from_x, from_y, to_x, to_y) {
  return Math.atan2(to_y - from_y, to_x - from_x);
}

module.exports = { look_direction_2d_js };

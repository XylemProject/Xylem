// xylem:job xylem:math.rotate_vector_2d
// xylem:function rotate_vector_2d_js

function rotate_vector_2d_js(vx, vy, angle_radians) {
  const c = Math.cos(angle_radians);
  const s = Math.sin(angle_radians);
  return [vx * c - vy * s, vx * s + vy * c];
}

module.exports = { rotate_vector_2d_js };

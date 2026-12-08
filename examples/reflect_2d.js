// xylem:job xylem:math.reflect_2d
// xylem:function reflect_2d_js

function reflect_2d_js(vx, vy, nx, ny) {
  const d = vx * nx + vy * ny;
  return [vx - 2 * d * nx, vy - 2 * d * ny];
}

module.exports = { reflect_2d_js };

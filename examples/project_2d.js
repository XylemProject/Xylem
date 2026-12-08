// xylem:job xylem:math.project_2d
// xylem:function project_2d_js

function project_2d_js(vx, vy, ox, oy) {
  const denom = ox * ox + oy * oy;
  if (denom === 0) {
    return [0.0, 0.0];
  }
  const scale = (vx * ox + vy * oy) / denom;
  return [scale * ox, scale * oy];
}

module.exports = { project_2d_js };

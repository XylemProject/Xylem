// xylem:job xylem:math.project_3d
// xylem:function project_3d_js

function project_3d_js(vx, vy, vz, ox, oy, oz) {
  const denom = ox * ox + oy * oy + oz * oz;
  if (denom === 0) {
    return [0.0, 0.0, 0.0];
  }
  const scale = (vx * ox + vy * oy + vz * oz) / denom;
  return [scale * ox, scale * oy, scale * oz];
}

module.exports = { project_3d_js };

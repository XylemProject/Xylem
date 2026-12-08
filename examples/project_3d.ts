// xylem:job xylem:math.project_3d
// xylem:function project_3d_ts

export function project_3d_ts(vx: number, vy: number, vz: number, ox: number, oy: number, oz: number): [number, number, number] {
  const denom = ox * ox + oy * oy + oz * oz;
  if (denom === 0) {
    return [0.0, 0.0, 0.0];
  }
  const scale = (vx * ox + vy * oy + vz * oz) / denom;
  return [scale * ox, scale * oy, scale * oz];
}

// xylem:job xylem:math.project_2d
// xylem:function project_2d_ts

export function project_2d_ts(vx: number, vy: number, ox: number, oy: number): [number, number] {
  const denom = ox * ox + oy * oy;
  if (denom === 0) {
    return [0.0, 0.0];
  }
  const scale = (vx * ox + vy * oy) / denom;
  return [scale * ox, scale * oy];
}

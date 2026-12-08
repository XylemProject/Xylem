// xylem:job xylem:math.reflect_2d
// xylem:function reflect_2d_ts

export function reflect_2d_ts(vx: number, vy: number, nx: number, ny: number): [number, number] {
  const d = vx * nx + vy * ny;
  return [vx - 2 * d * nx, vy - 2 * d * ny];
}

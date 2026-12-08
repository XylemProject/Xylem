// xylem:job xylem:math.reflect_3d
// xylem:function reflect_3d_ts

export function reflect_3d_ts(vx: number, vy: number, vz: number, nx: number, ny: number, nz: number): [number, number, number] {
  const d = vx * nx + vy * ny + vz * nz;
  return [vx - 2 * d * nx, vy - 2 * d * ny, vz - 2 * d * nz];
}

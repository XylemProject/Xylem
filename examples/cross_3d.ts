// xylem:job xylem:math.cross_3d
// xylem:function cross_3d_ts

export function cross_3d_ts(x1: number, y1: number, z1: number, x2: number, y2: number, z2: number): [number, number, number] {
  return [y1 * z2 - z1 * y2, z1 * x2 - x1 * z2, x1 * y2 - y1 * x2];
}

// xylem:job xylem:math.angle_between_3d
// xylem:function angle_between_3d_ts

export function angle_between_3d_ts(x1: number, y1: number, z1: number, x2: number, y2: number, z2: number): number {
  const cx = y1 * z2 - z1 * y2;
  const cy = z1 * x2 - x1 * z2;
  const cz = x1 * y2 - y1 * x2;
  return Math.atan2(Math.sqrt(cx * cx + cy * cy + cz * cz), x1 * x2 + y1 * y2 + z1 * z2);
}

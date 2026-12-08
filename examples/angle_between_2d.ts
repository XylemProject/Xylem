// xylem:job xylem:math.angle_between_2d
// xylem:function angle_between_2d_ts

export function angle_between_2d_ts(x1: number, y1: number, x2: number, y2: number): number {
  return Math.atan2(Math.abs(x1 * y2 - y1 * x2), x1 * x2 + y1 * y2);
}

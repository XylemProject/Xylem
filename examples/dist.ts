// xylem:job xylem:math.dist
// xylem:function dist_ts

export function dist_ts(x1: number, y1: number, x2: number, y2: number): number {
  return Math.hypot(x2 - x1, y2 - y1);
}

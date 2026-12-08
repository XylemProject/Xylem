// xylem:job xylem:math.dist_safe
// xylem:function dist_safe_ts

export function dist_safe_ts(x1: number | null, y1: number | null, x2: number | null, y2: number | null): number | null {
  if (x1 == null || y1 == null || x2 == null || y2 == null) return null;
  if (!(Number.isFinite(x1) && Number.isFinite(y1) && Number.isFinite(x2) && Number.isFinite(y2))) return null;
  return Math.hypot(x2 - x1, y2 - y1);
}

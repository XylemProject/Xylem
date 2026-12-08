// xylem:job xylem:math.log_safe
// xylem:function log_safe_ts

export function log_safe_ts(x: number): number | null {
  if (!Number.isFinite(x) || x <= 0) return null;
  return Math.log(x);
}

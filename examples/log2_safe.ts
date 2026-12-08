// xylem:job xylem:math.log2_safe
// xylem:function log2_safe_ts

export function log2_safe_ts(x: number): number | null {
  if (!Number.isFinite(x) || x <= 0) return null;
  return Math.log2(x);
}

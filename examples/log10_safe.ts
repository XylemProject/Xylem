// xylem:job xylem:math.log10_safe
// xylem:function log10_safe_ts

export function log10_safe_ts(x: number): number | null {
  if (!Number.isFinite(x) || x <= 0) return null;
  return Math.log10(x);
}

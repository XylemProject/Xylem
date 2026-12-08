// xylem:job xylem:math.hypot_safe
// xylem:function hypot_safe_ts

export function hypot_safe_ts(a: number | null, b: number | null): number | null {
  if (a == null || b == null) return null;
  if (!(Number.isFinite(a) && Number.isFinite(b))) return null;
  return Math.hypot(a, b);
}

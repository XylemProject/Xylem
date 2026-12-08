// xylem:job xylem:math.hypot3_safe
// xylem:function hypot3_safe_ts

export function hypot3_safe_ts(a: number | null, b: number | null, c: number | null): number | null {
  if (a == null || b == null || c == null) return null;
  if (!(Number.isFinite(a) && Number.isFinite(b) && Number.isFinite(c))) return null;
  return Math.sqrt(a * a + b * b + c * c);
}

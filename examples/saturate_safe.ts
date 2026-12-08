// xylem:job xylem:math.saturate_safe
// xylem:function saturate_safe_ts

export function saturate_safe_ts(value: number): number | null {
  if (!(Number.isFinite(value))) return null;
  if (value < 0) return 0;
  if (value > 1) return 1;
  return value;
}

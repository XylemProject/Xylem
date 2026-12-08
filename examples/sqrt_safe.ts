// xylem:job xylem:math.sqrt_safe
// xylem:function sqrt_safe_ts

export function sqrt_safe_ts(x: number): number | null {
  if (x < 0) return null;
  return Math.sqrt(x);
}

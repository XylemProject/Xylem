// xylem:job xylem:math.gain_safe
// xylem:function gain_safe_ts

export function gain_safe_ts(x: number): number | null {
  if (!(Number.isFinite(x))) return null;
  return x < 0.5 ? 0.5 * (2 * x) ** 0.5 : 1 - 0.5 * (2 * (1 - x)) ** 0.5;
}

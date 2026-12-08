// xylem:job xylem:math.inverse_lerp_safe
// xylem:function inverse_lerp_safe_ts

export function inverse_lerp_safe_ts(a: number, b: number, x: number): number | null {
  if (!(Number.isFinite(a) && Number.isFinite(b) && Number.isFinite(x))) return null;
  if (a === b) return null;
  return (x - a) / (b - a);
}

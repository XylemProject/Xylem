// xylem:job xylem:math.inverse_lerp_unclamped
// xylem:function inverse_lerp_unclamped_ts

export function inverse_lerp_unclamped_ts(a: number, b: number, x: number): number | null {
  if (a === b) return null;
  return (x - a) / (b - a);
}

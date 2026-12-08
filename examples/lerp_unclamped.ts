// xylem:job xylem:math.lerp_unclamped
// xylem:function lerp_unclamped_ts

export function lerp_unclamped_ts(a: number, b: number, t: number): number {
  return a + (b - a) * t;
}

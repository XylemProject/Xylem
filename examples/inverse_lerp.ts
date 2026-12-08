// xylem:job xylem:math.inverse_lerp
// xylem:function inverse_lerp_ts

export function inverse_lerp_ts(a: number, b: number, x: number): number {
  return (x - a) / (b - a);
}

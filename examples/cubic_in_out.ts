// xylem:job xylem:math.cubic_in_out
// xylem:function cubic_in_out_ts

export function cubic_in_out_ts(t: number): number {
  return t < 0.5 ? 4 * t * t * t : 1 - 4 * (1 - t) ** 3;
}

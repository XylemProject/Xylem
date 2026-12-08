// xylem:job xylem:math.back_out
// xylem:function back_out_ts

export function back_out_ts(t: number): number {
  return 1 + (t - 1) ** 2 * (2.70158 * (t - 1) + 1.70158);
}

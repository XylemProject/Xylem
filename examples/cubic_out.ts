// xylem:job xylem:math.cubic_out
// xylem:function cubic_out_ts

export function cubic_out_ts(t: number): number {
  return 1 - (1 - t) ** 3;
}

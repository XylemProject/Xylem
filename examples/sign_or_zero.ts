// xylem:job xylem:math.sign_or_zero
// xylem:function sign_or_zero_ts

export function sign_or_zero_ts(x: number): number {
  return x < 0 ? -1 : x > 0 ? 1 : 0;
}

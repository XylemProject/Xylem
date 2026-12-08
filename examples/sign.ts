// xylem:job xylem:math.sign
// xylem:function sign_ts

export function sign_ts(value: number): number {
  if (value < 0) return -1;
  if (value > 0) return 1;
  return 0;
}

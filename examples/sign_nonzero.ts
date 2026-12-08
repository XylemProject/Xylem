// xylem:job xylem:math.sign_nonzero
// xylem:function sign_nonzero_ts

export function sign_nonzero_ts(x: number): number {
  return Number(x > 0) - Number(x < 0);
}

// xylem:job xylem:math.diff
// xylem:function diff_ts

export function diff_ts(x: number, y: number): number {
  return x >= y ? x - y : y - x;
}

// xylem:job xylem:math.in_range
// xylem:function in_range_ts

export function in_range_ts(x: number, low: number, high: number): boolean {
  return low <= x && x <= high;
}

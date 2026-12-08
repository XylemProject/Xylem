// xylem:job xylem:math.min_value
// xylem:function min_value_ts

export function min_value_ts(left: number, right: number): number {
  if (left < right) return left;
  return right;
}

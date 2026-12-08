// xylem:job xylem:math.max_value
// xylem:function max_value_ts

export function max_value_ts(left: number, right: number): number {
  if (left > right) return left;
  return right;
}

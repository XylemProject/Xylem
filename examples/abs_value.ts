// xylem:job xylem:math.abs_value
// xylem:function abs_value_ts

export function abs_value_ts(value: number): number {
  if (value < 0) return -value;
  return value;
}

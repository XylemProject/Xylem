// xylem:job xylem:math.is_power_of_two
// xylem:function is_power_of_two_ts

export function is_power_of_two_ts(n: number): boolean {
  return n > 0 && (n & (n - 1)) === 0;
}

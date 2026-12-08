// xylem:job xylem:math.next_power_of_two
// xylem:function next_power_of_two_ts

export function next_power_of_two_ts(n: number): number {
  let p = 1;
  while (p < n) {
    p *= 2;
  }
  return p;
}

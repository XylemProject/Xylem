// xylem:job xylem:math.gain
// xylem:function gain_ts

export function gain_ts(x: number): number {
  return x < 0.5 ? 0.5 * (2 * x) ** 0.5 : 1 - 0.5 * (2 * (1 - x)) ** 0.5;
}

// xylem:job xylem:math.exp_decay
// xylem:function exp_decay_ts

export function exp_decay_ts(value: number, rate: number, t: number): number {
  return value * Math.exp(-rate * t);
}

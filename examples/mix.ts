// xylem:job xylem:math.mix
// xylem:function mix_ts

export function mix_ts(a: number, b: number, t: number): number {
  return a + (b - a) * t;
}

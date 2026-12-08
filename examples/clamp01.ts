// xylem:job xylem:math.clamp01
// xylem:function clamp01_ts

export function clamp01_ts(x: number): number {
  return x < 0 ? 0 : x > 1 ? 1 : x;
}

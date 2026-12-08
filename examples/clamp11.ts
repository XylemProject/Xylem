// xylem:job xylem:math.clamp11
// xylem:function clamp11_ts

export function clamp11_ts(x: number): number {
  return x < -1 ? -1 : x > 1 ? 1 : x;
}

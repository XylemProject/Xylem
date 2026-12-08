// xylem:job xylem:math.smootherstep01
// xylem:function smootherstep01_ts

export function smootherstep01_ts(t: number): number {
  return t * t * t * (t * (t * 6 - 15) + 10);
}

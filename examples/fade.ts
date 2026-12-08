// xylem:job xylem:math.fade
// xylem:function fade_ts

export function fade_ts(t: number): number {
  return t * t * t * (t * (t * 6 - 15) + 10);
}

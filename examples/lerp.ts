// xylem:job xylem:math.lerp
// xylem:function lerp_ts

export function lerp_ts(start: number, end: number, t: number): number {
  return start + (end - start) * t;
}

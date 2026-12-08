// xylem:job xylem:math.smoothstep01
// xylem:function smoothstep01_ts

export function smoothstep01_ts(t: number): number {
  return t * t * (3 - 2 * t);
}

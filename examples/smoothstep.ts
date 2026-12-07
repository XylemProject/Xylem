// xylem:job xylem:math.smoothstep
// xylem:function smoothstep_ts

export function smoothstep_ts(edge0: number, edge1: number, x: number): number {
  let t = (x - edge0) / (edge1 - edge0);
  if (t < 0) {
    t = 0;
  }
  if (t > 1) {
    t = 1;
  }
  return t * t * (3 - 2 * t);
}

// xylem:job xylem:math.smootherstep
// xylem:function smootherstep_ts

export function smootherstep_ts(edge0: number, edge1: number, x: number): number {
  const t = (x - edge0) / (edge1 - edge0);
  return 0 <= t && t <= 1 ? t * t * t * (t * (t * 6 - 15) + 10) : t < 0 ? 0 : 1;
}

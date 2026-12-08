// xylem:job xylem:math.smootherstep_unclamped
// xylem:function smootherstep_unclamped_ts

export function smootherstep_unclamped_ts(edge0: number, edge1: number, x: number): number | null {
  if (edge0 === edge1) return null;
  const t = (x - edge0) / (edge1 - edge0);
  return t * t * t * (t * (t * 6 - 15) + 10);
}

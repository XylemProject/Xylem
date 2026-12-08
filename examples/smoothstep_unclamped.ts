// xylem:job xylem:math.smoothstep_unclamped
// xylem:function smoothstep_unclamped_ts

export function smoothstep_unclamped_ts(edge0: number, edge1: number, x: number): number | null {
  if (edge0 === edge1) return null;
  const t = (x - edge0) / (edge1 - edge0);
  return t * t * (3 - 2 * t);
}

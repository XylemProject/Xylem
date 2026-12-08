// xylem:job xylem:math.smootherstep_safe
// xylem:function smootherstep_safe_ts

export function smootherstep_safe_ts(edge0: number, edge1: number, x: number): number | null {
  if (!(Number.isFinite(edge0) && Number.isFinite(edge1) && Number.isFinite(x))) return null;
  if (edge0 === edge1) return null;
  const t = (x - edge0) / (edge1 - edge0);
  if (t < 0) return 0.0;
  if (t > 1) return 1.0;
  return t * t * t * (t * (t * 6 - 15) + 10);
}

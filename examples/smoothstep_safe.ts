// xylem:job xylem:math.smoothstep_safe
// xylem:function smoothstep_safe_ts

export function smoothstep_safe_ts(edge0: number, edge1: number, x: number): number | null {
  if (!(Number.isFinite(edge0) && Number.isFinite(edge1) && Number.isFinite(x))) return null;
  if (edge0 === edge1) return null;
  let t = (x - edge0) / (edge1 - edge0);
  if (t < 0) t = 0;
  if (t > 1) t = 1;
  return t * t * (3 - 2 * t);
}

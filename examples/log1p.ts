// xylem:job xylem:math.log1p
// xylem:function log1p_ts

export function log1p_ts(x: number): number | null {
  if (!Number.isFinite(x) || x <= -1) return null;
  return Math.log1p(x);
}

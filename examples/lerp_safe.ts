// xylem:job xylem:math.lerp_safe
// xylem:function lerp_safe_ts

export function lerp_safe_ts(start: number, end: number, t: number): number | null {
  if (!(Number.isFinite(start) && Number.isFinite(end) && Number.isFinite(t))) return null;
  return start + (end - start) * t;
}

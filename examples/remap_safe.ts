// xylem:job xylem:math.remap_safe
// xylem:function remap_safe_ts

export function remap_safe_ts(x: number, in_min: number, in_max: number, out_min: number, out_max: number): number | null {
  if (!(Number.isFinite(x) && Number.isFinite(in_min) && Number.isFinite(in_max) && Number.isFinite(out_min) && Number.isFinite(out_max))) return null;
  if (in_min === in_max) return null;
  return out_min + (out_max - out_min) * (x - in_min) / (in_max - in_min);
}

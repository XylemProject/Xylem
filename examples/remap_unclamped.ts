// xylem:job xylem:math.remap_unclamped
// xylem:function remap_unclamped_ts

export function remap_unclamped_ts(x: number, in_min: number, in_max: number, out_min: number, out_max: number): number | null {
  if (in_min === in_max) return null;
  return out_min + (out_max - out_min) * (x - in_min) / (in_max - in_min);
}

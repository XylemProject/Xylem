// xylem:job xylem:math.map_range
// xylem:function map_range_ts

export function map_range_ts(value: number, in_min: number, in_max: number, out_min: number, out_max: number): number {
  if (in_max === in_min) return out_min;
  const t = (value - in_min) / (in_max - in_min);
  return out_min + (out_max - out_min) * t;
}

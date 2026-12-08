// xylem:job xylem:math.cos_deg
// xylem:function cos_deg_ts

function _radians(x: number): number {
  // math.radians: x * (pi / 180).
  return x * (Math.PI / 180.0);
}

export function cos_deg_ts(d: number): number {
  return Math.cos(_radians(d));
}

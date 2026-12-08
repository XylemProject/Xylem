// xylem:job xylem:math.sin_deg
// xylem:function sin_deg_ts

function _radians(x: number): number {
  // math.radians: x * (pi / 180).
  return x * (Math.PI / 180.0);
}

export function sin_deg_ts(d: number): number {
  return Math.sin(_radians(d));
}

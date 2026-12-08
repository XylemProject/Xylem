// xylem:job xylem:math.radians
// xylem:function radians_ts

function _radians(x: number): number {
  // math.radians: x * (pi / 180).
  return x * (Math.PI / 180.0);
}

export function radians_ts(d: number): number {
  return _radians(d);
}

// xylem:job xylem:math.degrees
// xylem:function degrees_ts

function _degrees(x: number): number {
  // math.degrees: x * (180 / pi).
  return x * (180.0 / Math.PI);
}

export function degrees_ts(r: number): number {
  return _degrees(r);
}

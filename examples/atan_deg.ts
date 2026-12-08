// xylem:job xylem:math.atan_deg
// xylem:function atan_deg_ts

function _degrees(x: number): number {
  // math.degrees: x * (180 / pi).
  return x * (180.0 / Math.PI);
}

export function atan_deg_ts(x: number): number | null {
  if (!(Number.isFinite(x))) return null;
  return _degrees(Math.atan(x));
}

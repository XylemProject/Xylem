// xylem:job xylem:math.asin_deg
// xylem:function asin_deg_ts

function _degrees(x: number): number {
  // math.degrees: x * (180 / pi).
  return x * (180.0 / Math.PI);
}

export function asin_deg_ts(x: number): number | null {
  if (x < -1 || x > 1) return null;
  return _degrees(Math.asin(x));
}

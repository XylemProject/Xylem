// xylem:job xylem:math.hypot_deg
// xylem:function hypot_deg_ts

function _degrees(x: number): number {
  // math.degrees: x * (180 / pi).
  return x * (180.0 / Math.PI);
}

export function hypot_deg_ts(a: number, b: number): number | null {
  const h = Math.hypot(a, b);
  if (h === 0) return null;
  return _degrees(Math.asin(a / h));
}

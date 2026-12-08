// xylem:job xylem:math.atan2_deg
// xylem:function atan2_deg_ts

function _degrees(x: number): number {
  // math.degrees: x * (180 / pi).
  return x * (180.0 / Math.PI);
}

export function atan2_deg_ts(y: number, x: number): number {
  let r = _degrees(Math.atan2(y, x));
  if (r <= -180) r += 360;
  return r;
}

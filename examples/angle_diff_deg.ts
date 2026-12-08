// xylem:job xylem:math.angle_diff_deg
// xylem:function angle_diff_deg_ts

function _pymod(a: number, b: number): number {
  // Python float %: the result takes the sign of the divisor.
  let m = a % b;
  if (m !== 0) {
    if ((b < 0) !== (m < 0)) m += b;
  } else {
    m = b < 0 ? -0 : 0;
  }
  return m;
}

export function angle_diff_deg_ts(a: number, b: number): number {
  let d = _pymod(b - a + 180, 360) - 180;
  if (d === -180) d = 180;
  return d;
}

// xylem:job xylem:math.angle_diff
// xylem:function angle_diff_ts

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

export function angle_diff_ts(a: number, b: number): number {
  return _pymod(b - a + Math.PI, 2 * Math.PI) - Math.PI;
}

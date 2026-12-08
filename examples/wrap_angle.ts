// xylem:job xylem:math.wrap_angle
// xylem:function wrap_angle_ts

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

export function wrap_angle_ts(a: number): number {
  return _pymod(a + Math.PI, 2 * Math.PI) - Math.PI;
}

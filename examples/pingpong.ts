// xylem:job xylem:math.pingpong
// xylem:function pingpong_ts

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

export function pingpong_ts(x: number, length: number): number {
  return Math.abs(_pymod(x, 2 * length) - length);
}

// xylem:job xylem:math.wrap_pi
// xylem:function wrap_pi_ts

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

export function wrap_pi_ts(a: number): number {
  let r = _pymod(a, 2 * Math.PI);
  if (r > Math.PI) r -= 2 * Math.PI;
  return r;
}

// xylem:job xylem:math.wrap_180
// xylem:function wrap_180_ts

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

export function wrap_180_ts(d: number): number {
  let r = _pymod(d, 360);
  if (r > 180) r -= 360;
  return r;
}

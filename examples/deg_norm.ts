// xylem:job xylem:math.deg_norm
// xylem:function deg_norm_ts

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

export function deg_norm_ts(d: number): number {
  return _pymod(d, 360);
}

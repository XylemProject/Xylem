// xylem:job xylem:math.even
// xylem:function even_ts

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

export function even_ts(x: number): boolean {
  return _pymod(x, 2) === 0;
}

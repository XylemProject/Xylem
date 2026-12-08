// xylem:job xylem:math.noise01
// xylem:function noise01_ts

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

export function noise01_ts(x: number): number {
  return Math.abs(_pymod(x * 12.9898, 1));
}

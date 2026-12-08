// xylem:job xylem:math.deg_lerp
// xylem:function deg_lerp_ts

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

export function deg_lerp_ts(a: number, b: number, t: number): number {
  const d = _pymod(b - a + 180, 360) - 180;
  return a + d * t;
}

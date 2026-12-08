// xylem:job xylem:math.wrap_degrees_safe
// xylem:function wrap_degrees_safe_ts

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

export function wrap_degrees_safe_ts(d: number): number | null {
  if (!(Number.isFinite(d))) return null;
  return _pymod(d + 180, 360) - 180;
}

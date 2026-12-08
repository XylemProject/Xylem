// xylem:job xylem:math.triangle_wave_safe
// xylem:function triangle_wave_safe_ts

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

export function triangle_wave_safe_ts(x: number): number | null {
  if (!(Number.isFinite(x))) return null;
  return 1 - Math.abs(2 * _pymod(x, 1) - 1);
}

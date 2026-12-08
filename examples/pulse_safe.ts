// xylem:job xylem:math.pulse_safe
// xylem:function pulse_safe_ts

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

export function pulse_safe_ts(x: number, duty: number): number | null {
  if (!(Number.isFinite(x) && Number.isFinite(duty))) return null;
  if (duty <= 0 || duty >= 1) return null;
  return _pymod(x, 1) < duty ? 1 : 0;
}

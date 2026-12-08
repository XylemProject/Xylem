// xylem:job xylem:math.tan_deg
// xylem:function tan_deg_ts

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

function _radians(x: number): number {
  // math.radians: x * (pi / 180).
  return x * (Math.PI / 180.0);
}

export function tan_deg_ts(d: number): number | null {
  if (_pymod(d, 180) === 90) return null;
  return Math.tan(_radians(d));
}

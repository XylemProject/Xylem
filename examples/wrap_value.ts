// xylem:job xylem:math.wrap_value
// xylem:function wrap_value_ts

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

export function wrap_value_ts(value: number, low: number, high: number): number {
  const span = high - low;
  if (span === 0) return low;
  const offset = value - low;
  return low + _pymod(offset, span);
}

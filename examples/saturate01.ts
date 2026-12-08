// xylem:job xylem:math.saturate01
// xylem:function saturate01_ts

function _pymax(a: number, b: number): number {
  // Python max(a, b): keeps a unless b is strictly greater.
  return b > a ? b : a;
}

function _pymin(a: number, b: number): number {
  // Python min(a, b): keeps a unless b is strictly smaller.
  return b < a ? b : a;
}

export function saturate01_ts(x: number): number {
  return _pymin(1, _pymax(0, x));
}

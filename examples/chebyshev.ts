// xylem:job xylem:math.chebyshev
// xylem:function chebyshev_ts

function _pymax(a: number, b: number): number {
  // Python max(a, b): keeps a unless b is strictly greater.
  return b > a ? b : a;
}

export function chebyshev_ts(x1: number, y1: number, x2: number, y2: number): number {
  return _pymax(Math.abs(x2 - x1), Math.abs(y2 - y1));
}

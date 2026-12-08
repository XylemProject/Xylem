// xylem:job xylem:math.chebyshev_safe
// xylem:function chebyshev_safe_ts

function _pymax(a: number, b: number): number {
  // Python max(a, b): keeps a unless b is strictly greater.
  return b > a ? b : a;
}

export function chebyshev_safe_ts(x1: number | null, y1: number | null, x2: number | null, y2: number | null): number | null {
  if (x1 == null || y1 == null || x2 == null || y2 == null) return null;
  if (!(Number.isFinite(x1) && Number.isFinite(y1) && Number.isFinite(x2) && Number.isFinite(y2))) return null;
  return _pymax(Math.abs(x2 - x1), Math.abs(y2 - y1));
}

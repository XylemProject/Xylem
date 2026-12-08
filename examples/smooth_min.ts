// xylem:job xylem:math.smooth_min
// xylem:function smooth_min_ts

function _pymax(a: number, b: number): number {
  // Python max(a, b): keeps a unless b is strictly greater.
  return b > a ? b : a;
}

function _pymin(a: number, b: number): number {
  // Python min(a, b): keeps a unless b is strictly smaller.
  return b < a ? b : a;
}

export function smooth_min_ts(a: number, b: number, k: number): number {
  if (k <= 0) return _pymin(a, b);
  const h = _pymax(k - Math.abs(a - b), 0) / k;
  return _pymin(a, b) - h * h * k * 0.25;
}

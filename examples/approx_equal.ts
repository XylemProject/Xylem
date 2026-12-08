// xylem:job xylem:math.approx_equal
// xylem:function approx_equal_ts

export function approx_equal_ts(x: number, y: number, eps: number): boolean | null {
  if (!(Number.isFinite(x) && Number.isFinite(y) && Number.isFinite(eps)) || eps < 0) return null;
  return Math.abs(x - y) <= eps;
}

// xylem:job xylem:math.sinc
// xylem:function sinc_ts

export function sinc_ts(x: number): number | null {
  if (!(Number.isFinite(x))) return null;
  if (x === 0) return 1.0;
  return Math.sin(x) / x;
}

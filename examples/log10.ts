// xylem:job xylem:math.log10
// xylem:function log10_ts

export function log10_ts(x: number): number | null {
  if (x <= 0) return null;
  return Math.log10(x);
}

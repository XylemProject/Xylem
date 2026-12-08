// xylem:job xylem:math.log2
// xylem:function log2_ts

export function log2_ts(x: number): number | null {
  if (x <= 0) return null;
  return Math.log2(x);
}

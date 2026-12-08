// xylem:job xylem:math.log
// xylem:function log_ts

export function log_ts(x: number): number | null {
  if (x <= 0) return null;
  return Math.log(x);
}

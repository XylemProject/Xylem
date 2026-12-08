// xylem:job xylem:math.expm1
// xylem:function expm1_ts

export function expm1_ts(x: number): number | null {
  if (!(Number.isFinite(x))) return null;
  return Math.expm1(x);
}

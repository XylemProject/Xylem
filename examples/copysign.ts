// xylem:job xylem:math.copysign
// xylem:function copysign_ts

export function copysign_ts(x: number, y: number): number | null {
  if (!(Number.isFinite(x) && Number.isFinite(y))) return null;
  if (y < 0) return -Math.abs(x);
  return Math.abs(x);
}

// xylem:job xylem:math.fmod
// xylem:function fmod_ts

export function fmod_ts(x: number, y: number): number | null {
  if (!(Number.isFinite(x) && Number.isFinite(y)) || y === 0) return null;
  return x % y;
}

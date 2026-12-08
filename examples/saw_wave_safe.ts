// xylem:job xylem:math.saw_wave_safe
// xylem:function saw_wave_safe_ts

export function saw_wave_safe_ts(x: number): number | null {
  if (!(Number.isFinite(x))) return null;
  return x - Math.floor(x);
}

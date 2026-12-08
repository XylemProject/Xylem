// xylem:job xylem:math.mix_safe
// xylem:function mix_safe_ts

export function mix_safe_ts(a: number, b: number, t: number): number | null {
  if (!(Number.isFinite(a) && Number.isFinite(b) && Number.isFinite(t))) return null;
  return a + (b - a) * t;
}

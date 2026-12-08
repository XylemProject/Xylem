// xylem:job xylem:math.damp_safe
// xylem:function damp_safe_ts

export function damp_safe_ts(current: number, target: number, rate: number, dt: number): number | null {
  if (!(Number.isFinite(current) && Number.isFinite(target) && Number.isFinite(rate) && Number.isFinite(dt))) return null;
  if (dt <= 0) return null;
  return current + (target - current) * (1 - Math.exp(-rate * dt));
}

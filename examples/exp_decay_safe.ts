// xylem:job xylem:math.exp_decay_safe
// xylem:function exp_decay_safe_ts

export function exp_decay_safe_ts(value: number, rate: number, t: number): number | null {
  if (!(Number.isFinite(value) && Number.isFinite(rate) && Number.isFinite(t))) return null;
  if (t < 0) return null;
  return value * Math.exp(-rate * t);
}

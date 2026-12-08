// xylem:job xylem:math.approach
// xylem:function approach_ts

export function approach_ts(current: number, target: number, step: number): number {
  if (step < 0) step = -step;
  if (current < target) {
    const next_value = current + step;
    if (next_value > target) return target;
    return next_value;
  }
  const next_value = current - step;
  if (next_value < target) return target;
  return next_value;
}

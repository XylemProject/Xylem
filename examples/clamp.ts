// xylem:job xylem:util.clamp
// xylem:function clamp_ts

export function clamp_ts(value: number, minimum: number, maximum: number): number {
  if (value < minimum) {
    return minimum;
  }
  if (value > maximum) {
    return maximum;
  }
  return value;
}

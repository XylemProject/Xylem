// xylem:job xylem:math.deadzone
// xylem:function deadzone_ts

export function deadzone_ts(value: number, threshold: number): number {
  if (threshold < 0) threshold = -threshold;
  if (value < 0) {
    if (-value <= threshold) return 0;
    return value;
  }
  if (value <= threshold) return 0;
  return value;
}

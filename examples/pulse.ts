// xylem:job xylem:math.pulse
// xylem:function pulse_ts

export function pulse_ts(x: number, low: number, high: number): number {
  return low <= x && x <= high ? 1 : 0;
}

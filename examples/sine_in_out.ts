// xylem:job xylem:math.sine_in_out
// xylem:function sine_in_out_ts

export function sine_in_out_ts(t: number): number {
  return 0.5 * (1 - Math.cos(Math.PI * t));
}

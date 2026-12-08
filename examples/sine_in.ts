// xylem:job xylem:math.sine_in
// xylem:function sine_in_ts

export function sine_in_ts(t: number): number {
  return 1 - Math.cos(t * Math.PI / 2);
}

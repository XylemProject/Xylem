// xylem:job xylem:math.ease_in_out
// xylem:function ease_in_out_ts

export function ease_in_out_ts(t: number): number {
  return t < 0.5 ? 2 * t * t : -1 + (4 - 2 * t) * t;
}

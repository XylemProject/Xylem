// xylem:job xylem:math.ease_out
// xylem:function ease_out_ts

export function ease_out_ts(t: number): number {
  return t * (2 - t);
}

// xylem:job xylem:math.quad_in_out
// xylem:function quad_in_out_ts

export function quad_in_out_ts(t: number): number {
  return t < 0.5 ? 2 * t * t : -1 + (4 - 2 * t) * t;
}

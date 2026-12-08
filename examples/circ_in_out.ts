// xylem:job xylem:math.circ_in_out
// xylem:function circ_in_out_ts

export function circ_in_out_ts(t: number): number {
  return t < 0.5 ? 0.5 * (1 - (1 - 2 * t) ** 0.5) : 0.5 * ((2 * t - 1) ** 0.5 + 1);
}

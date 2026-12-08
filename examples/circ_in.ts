// xylem:job xylem:math.circ_in
// xylem:function circ_in_ts

export function circ_in_ts(t: number): number {
  return 1 - (1 - t) ** 0.5;
}

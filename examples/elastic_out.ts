// xylem:job xylem:math.elastic_out
// xylem:function elastic_out_ts

export function elastic_out_ts(t: number): number {
  return t === 0 ? 0 : t === 1 ? 1 : 2 ** (-10 * t) * (t * 10 - 0.75) ** 0.5 + 1;
}

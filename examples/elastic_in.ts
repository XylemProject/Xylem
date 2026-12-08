// xylem:job xylem:math.elastic_in
// xylem:function elastic_in_ts

export function elastic_in_ts(t: number): number {
  return t === 0 ? 0 : t === 1 ? 1 : -(2 ** (10 * t - 10)) * (t * 10 - 10.75) ** 0.5;
}

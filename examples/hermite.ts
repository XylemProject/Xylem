// xylem:job xylem:math.hermite
// xylem:function hermite_ts

export function hermite_ts(t: number): number {
  return t * t * (3 - 2 * t);
}

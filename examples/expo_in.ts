// xylem:job xylem:math.expo_in
// xylem:function expo_in_ts

export function expo_in_ts(t: number): number {
  return t === 0 ? 0 : 2 ** (10 * (t - 1));
}

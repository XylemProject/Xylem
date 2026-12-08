// xylem:job xylem:math.expo_out
// xylem:function expo_out_ts

export function expo_out_ts(t: number): number {
  return t === 1 ? 1 : 1 - 2 ** (-10 * t);
}

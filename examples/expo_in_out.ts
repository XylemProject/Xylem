// xylem:job xylem:math.expo_in_out
// xylem:function expo_in_out_ts

export function expo_in_out_ts(t: number): number {
  return t === 0 ? 0 : t === 1 ? 1 : t < 0.5 ? 0.5 * 2 ** (20 * t - 10) : 1 - 0.5 * 2 ** (-20 * t + 10);
}

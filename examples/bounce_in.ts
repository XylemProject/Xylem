// xylem:job xylem:math.bounce_in
// xylem:function bounce_in_ts

function _bounce_out(t: number): number {
  return t < 1 / 2.75 ? 7.5625 * t * t : t < 2 / 2.75 ? 7.5625 * (t - 1.5 / 2.75) ** 2 + 0.75 : t < 2.5 / 2.75 ? 7.5625 * (t - 2.25 / 2.75) ** 2 + 0.9375 : 7.5625 * (t - 2.625 / 2.75) ** 2 + 0.984375;
}

export function bounce_in_ts(t: number): number {
  return 1 - _bounce_out(1 - t);
}

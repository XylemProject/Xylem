// xylem:job xylem:math.step_unclamped
// xylem:function step_unclamped_ts

export function step_unclamped_ts(edge: number, x: number, width: number): number | null {
  if (width <= 0) return null;
  return (x - edge) / width + 0.5;
}

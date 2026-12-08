// xylem:job xylem:math.step
// xylem:function step_ts

export function step_ts(edge: number, x: number): number {
  if (x < edge) return 0;
  return 1;
}

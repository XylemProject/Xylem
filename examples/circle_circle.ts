// xylem:job xylem:physics.circle_circle
// xylem:function circle_circle_ts

export function circle_circle_ts(c1x: number, c1y: number, r1: number, c2x: number, c2y: number, r2: number): boolean {
  const dx = c2x - c1x;
  const dy = c2y - c1y;
  const reach = r1 + r2;
  return dx * dx + dy * dy <= reach * reach;
}

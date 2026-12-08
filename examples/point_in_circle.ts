// xylem:job xylem:physics.point_in_circle
// xylem:function point_in_circle_ts

export function point_in_circle_ts(px: number, py: number, cx: number, cy: number, cr: number): boolean {
  const dx = px - cx;
  const dy = py - cy;
  return dx * dx + dy * dy <= cr * cr;
}

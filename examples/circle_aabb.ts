// xylem:job xylem:physics.circle_aabb
// xylem:function circle_aabb_ts

export function circle_aabb_ts(cx: number, cy: number, cr: number, ax: number, ay: number, aw: number, ah: number): boolean {
  const nearest_x = Math.min(Math.max(cx, ax), ax + aw);
  const nearest_y = Math.min(Math.max(cy, ay), ay + ah);
  const dx = cx - nearest_x;
  const dy = cy - nearest_y;
  return dx * dx + dy * dy <= cr * cr;
}

// xylem:job xylem:physics.point_in_aabb
// xylem:function point_in_aabb_ts

export function point_in_aabb_ts(px: number, py: number, ax: number, ay: number, aw: number, ah: number): boolean {
  return ax <= px && px <= ax + aw && ay <= py && py <= ay + ah;
}

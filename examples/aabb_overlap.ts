// xylem:job xylem:physics.aabb_overlap
// xylem:function aabb_overlap_ts

export function aabb_overlap_ts(ax: number, ay: number, aw: number, ah: number, bx: number, by: number, bw: number, bh: number): boolean {
  return ax < bx + bw && ax + aw > bx && ay < by + bh && ay + ah > by;
}

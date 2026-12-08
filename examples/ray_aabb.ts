// xylem:job xylem:physics.ray_aabb
// xylem:function ray_aabb_ts

export function ray_aabb_ts(rx: number, ry: number, rdx: number, rdy: number, ax: number, ay: number, aw: number, ah: number): number {
  let t_min = 0.0;
  let t_max = Infinity;
  if (rdx === 0) {
    if (rx < ax || rx > ax + aw) {
      return -1.0;
    }
  } else {
    let t1 = (ax - rx) / rdx;
    let t2 = (ax + aw - rx) / rdx;
    if (t1 > t2) {
      [t1, t2] = [t2, t1];
    }
    t_min = Math.max(t_min, t1);
    t_max = Math.min(t_max, t2);
    if (t_min > t_max) {
      return -1.0;
    }
  }
  if (rdy === 0) {
    if (ry < ay || ry > ay + ah) {
      return -1.0;
    }
  } else {
    let t1 = (ay - ry) / rdy;
    let t2 = (ay + ah - ry) / rdy;
    if (t1 > t2) {
      [t1, t2] = [t2, t1];
    }
    t_min = Math.max(t_min, t1);
    t_max = Math.min(t_max, t2);
    if (t_min > t_max) {
      return -1.0;
    }
  }
  return t_min;
}

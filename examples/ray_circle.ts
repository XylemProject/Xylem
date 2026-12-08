// xylem:job xylem:physics.ray_circle
// xylem:function ray_circle_ts

export function ray_circle_ts(rx: number, ry: number, rdx: number, rdy: number, cx: number, cy: number, cr: number): number {
  const fx = rx - cx;
  const fy = ry - cy;
  const c = fx * fx + fy * fy - cr * cr;
  if (c <= 0) {
    return 0.0;
  }
  const a = rdx * rdx + rdy * rdy;
  if (a === 0) {
    return -1.0;
  }
  const b = fx * rdx + fy * rdy;
  const disc = b * b - a * c;
  if (disc < 0) {
    return -1.0;
  }
  const t = (-b - Math.sqrt(disc)) / a;
  if (t < 0) {
    return -1.0;
  }
  return t;
}

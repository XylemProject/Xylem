// xylem:job xylem:math.rotate_vector_2d
// xylem:function rotate_vector_2d_ts

export function rotate_vector_2d_ts(vx: number, vy: number, angle_radians: number): [number, number] {
  const c = Math.cos(angle_radians);
  const s = Math.sin(angle_radians);
  return [vx * c - vy * s, vx * s + vy * c];
}

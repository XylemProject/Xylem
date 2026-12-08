// xylem:job xylem:physics.apply_drag
// xylem:function apply_drag_ts

export function apply_drag_ts(velocity: number, drag: number, dt: number): number {
  return velocity * (1 - drag * dt);
}

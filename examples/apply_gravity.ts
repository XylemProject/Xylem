// xylem:job xylem:physics.apply_gravity
// xylem:function apply_gravity_ts

export function apply_gravity_ts(velocity_y: number, gravity: number, dt: number): number {
  return velocity_y + gravity * dt;
}

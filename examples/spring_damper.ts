// xylem:job xylem:physics.spring_damper
// xylem:function spring_damper_ts

export function spring_damper_ts(current: number, target: number, velocity: number, k: number, damping: number, dt: number): [number, number] {
  const accel = k * (target - current) - damping * velocity;
  const new_velocity = velocity + accel * dt;
  const new_current = current + new_velocity * dt;
  return [new_current, new_velocity];
}

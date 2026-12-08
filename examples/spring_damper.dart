// xylem:job xylem:physics.spring_damper
// xylem:function spring_damper_dart

(double, double) spring_damper_dart(double current, double target, double velocity, double k, double damping, double dt) {
  final accel = k * (target - current) - damping * velocity;
  final new_velocity = velocity + accel * dt;
  final new_current = current + new_velocity * dt;
  return (new_current, new_velocity);
}

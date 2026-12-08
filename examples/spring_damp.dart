// xylem:job xylem:physics.spring_damp
// xylem:function spring_damp_dart

(double, double) spring_damp_dart(double current, double target, double velocity, double omega, double dt) {
  final x = omega * dt;
  final decay = 1.0 / (1.0 + x + 0.48 * x * x + 0.235 * x * x * x);
  final change = current - target;
  final temp = (velocity + omega * change) * dt;
  final new_velocity = (velocity - omega * temp) * decay;
  final new_current = target + (change + temp) * decay;
  return (new_current, new_velocity);
}

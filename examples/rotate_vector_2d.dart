// xylem:job xylem:math.rotate_vector_2d
// xylem:function rotate_vector_2d_dart

import 'dart:math' as math;

(double, double) rotate_vector_2d_dart(double vx, double vy, double angle_radians) {
  final c = math.cos(angle_radians);
  final s = math.sin(angle_radians);
  return (vx * c - vy * s, vx * s + vy * c);
}

// xylem:job xylem:physics.ray_circle
// xylem:function ray_circle_dart

import 'dart:math' as math;

double ray_circle_dart(double rx, double ry, double rdx, double rdy, double cx, double cy, double cr) {
  final fx = rx - cx;
  final fy = ry - cy;
  final c = fx * fx + fy * fy - cr * cr;
  if (c <= 0) {
    return 0.0;
  }
  final a = rdx * rdx + rdy * rdy;
  if (a == 0) {
    return -1.0;
  }
  final b = fx * rdx + fy * rdy;
  final disc = b * b - a * c;
  if (disc < 0) {
    return -1.0;
  }
  final t = (-b - math.sqrt(disc)) / a;
  if (t < 0) {
    return -1.0;
  }
  return t;
}

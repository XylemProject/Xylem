// xylem:job xylem:physics.circle_aabb
// xylem:function circle_aabb_dart

import 'dart:math' as math;

bool circle_aabb_dart(double cx, double cy, double cr, double ax, double ay, double aw, double ah) {
  final nearest_x = math.min(math.max(cx, ax), ax + aw);
  final nearest_y = math.min(math.max(cy, ay), ay + ah);
  final dx = cx - nearest_x;
  final dy = cy - nearest_y;
  return dx * dx + dy * dy <= cr * cr;
}

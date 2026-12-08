// xylem:job xylem:physics.ray_aabb
// xylem:function ray_aabb_dart

import 'dart:math' as math;

double ray_aabb_dart(double rx, double ry, double rdx, double rdy, double ax, double ay, double aw, double ah) {
  var t_min = 0.0;
  var t_max = double.infinity;
  if (rdx == 0) {
    if (rx < ax || rx > ax + aw) {
      return -1.0;
    }
  } else {
    var t1 = (ax - rx) / rdx;
    var t2 = (ax + aw - rx) / rdx;
    if (t1 > t2) {
      final tmp = t1;
      t1 = t2;
      t2 = tmp;
    }
    t_min = math.max(t_min, t1);
    t_max = math.min(t_max, t2);
    if (t_min > t_max) {
      return -1.0;
    }
  }
  if (rdy == 0) {
    if (ry < ay || ry > ay + ah) {
      return -1.0;
    }
  } else {
    var t1 = (ay - ry) / rdy;
    var t2 = (ay + ah - ry) / rdy;
    if (t1 > t2) {
      final tmp = t1;
      t1 = t2;
      t2 = tmp;
    }
    t_min = math.max(t_min, t1);
    t_max = math.min(t_max, t2);
    if (t_min > t_max) {
      return -1.0;
    }
  }
  return t_min;
}

// xylem:job xylem:math.atan2_deg
// xylem:function atan2_deg_dart

import 'dart:math' as math;

double atan2_deg_dart(double y, double x) {
  var r = _degrees(math.atan2(y, x));
  if (r <= -180) {
    r += 360;
  }
  return r;
}

double _degrees(double x) => x * (180.0 / math.pi);

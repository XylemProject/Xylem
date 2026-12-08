// xylem:job xylem:math.log10
// xylem:function log10_dart

import 'dart:math' as math;

double? log10_dart(double x) {
  if (x <= 0) {
    return null;
  }
  return _log10(x);
}

double _log10(double x) => math.log(x) / math.ln10;

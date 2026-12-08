// xylem:job xylem:math.log10_safe
// xylem:function log10_safe_dart

import 'dart:math' as math;

double? log10_safe_dart(double x) {
  if (!x.isFinite || x <= 0) {
    return null;
  }
  return _log10(x);
}

double _log10(double x) => math.log(x) / math.ln10;

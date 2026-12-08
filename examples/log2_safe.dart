// xylem:job xylem:math.log2_safe
// xylem:function log2_safe_dart

import 'dart:math' as math;

double? log2_safe_dart(double x) {
  if (!x.isFinite || x <= 0) {
    return null;
  }
  return _log2(x);
}

double _log2(double x) => math.log(x) / math.ln2;

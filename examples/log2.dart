// xylem:job xylem:math.log2
// xylem:function log2_dart

import 'dart:math' as math;

double? log2_dart(double x) {
  if (x <= 0) {
    return null;
  }
  return _log2(x);
}

double _log2(double x) => math.log(x) / math.ln2;

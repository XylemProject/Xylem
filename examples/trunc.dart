// xylem:job xylem:math.trunc
// xylem:function trunc_dart

double? trunc_dart(double x) {
  if (!x.isFinite) {
    return null;
  }
  if (x >= 0) {
    return _pyFloorDiv(x, 1);
  }
  return -_pyFloorDiv(-x, 1);
}

double _pyFloorDiv(double a, double b) {
  // Python float //, same steps as CPython's float_floor_div.
  var mod = a.remainder(b);
  var div = (a - mod) / b;
  if (mod != 0 && ((b < 0) != (mod < 0))) {
    div -= 1.0;
  }
  if (div != 0) {
    var fd = div.floorToDouble();
    if (div - fd > 0.5) {
      fd += 1.0;
    }
    return fd;
  }
  return (a / b).isNegative ? -0.0 : 0.0;
}

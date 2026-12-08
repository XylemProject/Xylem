// xylem:job xylem:math.round_to
// xylem:function round_to_dart

double round_to_dart(double x, double step) => _pyFloorDiv(x + step / 2, step) * step;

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

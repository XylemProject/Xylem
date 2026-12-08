// xylem:job xylem:math.shortest_arc_deg
// xylem:function shortest_arc_deg_dart

double shortest_arc_deg_dart(double a, double b) {
  var d = _pyMod(b - a, 360);
  if (d > 180) {
    d -= 360;
  }
  return d;
}

double _pyMod(double a, double b) {
  // Python float %: fmod, then shift into the divisor's sign.
  var mod = a.remainder(b);
  if (mod != 0) {
    if ((b < 0) != (mod < 0)) {
      mod += b;
    }
  } else {
    mod = b.isNegative ? -0.0 : 0.0;
  }
  return mod;
}

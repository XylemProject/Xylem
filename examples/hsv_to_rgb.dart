// xylem:job xylem:render.hsv_to_rgb
// xylem:function hsv_to_rgb_dart

(double, double, double) hsv_to_rgb_dart(double h, double s, double v) {
  if (s == 0) {
    return (v, v, v);
  }
  // Dart's double % is floor-mod for a positive divisor, like Python's.
  h = (h % 1.0) * 6.0;
  final i = h.floor();
  final f = h - i;
  final p = v * (1.0 - s);
  final q = v * (1.0 - s * f);
  final t = v * (1.0 - s * (1.0 - f));
  if (i == 0) {
    return (v, t, p);
  }
  if (i == 1) {
    return (q, v, p);
  }
  if (i == 2) {
    return (p, v, t);
  }
  if (i == 3) {
    return (p, q, v);
  }
  if (i == 4) {
    return (t, p, v);
  }
  return (v, p, q);
}

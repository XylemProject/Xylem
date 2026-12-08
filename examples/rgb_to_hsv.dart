// xylem:job xylem:render.rgb_to_hsv
// xylem:function rgb_to_hsv_dart

import 'dart:math' as math;

(double, double, double) rgb_to_hsv_dart(double r, double g, double b) {
  final high = math.max(math.max(r, g), b);
  final low = math.min(math.min(r, g), b);
  if (high == low) {
    return (0.0, 0.0, high);
  }
  final d = high - low;
  final s = d / high;
  double h;
  if (high == r) {
    // Dart's double % is floor-mod for a positive divisor, like Python's.
    h = ((g - b) / d) % 6.0;
  } else if (high == g) {
    h = (b - r) / d + 2.0;
  } else {
    h = (r - g) / d + 4.0;
  }
  return (h / 6.0, s, high);
}

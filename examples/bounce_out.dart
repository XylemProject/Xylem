// xylem:job xylem:math.bounce_out
// xylem:function bounce_out_dart

import 'dart:math' as math;

double bounce_out_dart(double t) => _bounceOut(t);

double _pow(double a, double b) => math.pow(a, b).toDouble();

double _bounceOut(double t) => t < 1 / 2.75
    ? 7.5625 * t * t
    : t < 2 / 2.75
        ? 7.5625 * _pow(t - 1.5 / 2.75, 2) + 0.75
        : t < 2.5 / 2.75
            ? 7.5625 * _pow(t - 2.25 / 2.75, 2) + 0.9375
            : 7.5625 * _pow(t - 2.625 / 2.75, 2) + 0.984375;

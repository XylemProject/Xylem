// xylem:job xylem:math.pulse
// xylem:function pulse_dart

int pulse_dart(double x, double low, double high) => low <= x && x <= high ? 1 : 0;

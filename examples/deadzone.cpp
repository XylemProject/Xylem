// xylem:job xylem:math.deadzone
// xylem:function deadzone_cpp
// xylem:signature double(double, double)

extern "C" double deadzone_cpp(double value, double threshold) {
    if (threshold < 0.0) {
        threshold = -threshold;
    }
    if (value < 0.0) {
        if (-value <= threshold) {
            return 0.0;
        }
        return value;
    }
    if (value <= threshold) {
        return 0.0;
    }
    return value;
}

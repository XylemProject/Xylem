// xylem:job xylem:util.clamp
// xylem:function clamp_cpp
// xylem:signature int(int, int, int)

extern "C" int clamp_cpp(int value, int minimum, int maximum) {
    if (value < minimum) {
        return minimum;
    }
    if (value > maximum) {
        return maximum;
    }
    return value;
}

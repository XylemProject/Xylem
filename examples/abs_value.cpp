// xylem:job xylem:math.abs_value
// xylem:function abs_value_cpp

extern "C" int abs_value_cpp(int value) {
    if (value < 0) {
        return -value;
    }
    return value;
}

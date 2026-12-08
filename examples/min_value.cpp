// xylem:job xylem:math.min_value
// xylem:function min_value_cpp

extern "C" int min_value_cpp(int left, int right) {
    if (left < right) {
        return left;
    }
    return right;
}

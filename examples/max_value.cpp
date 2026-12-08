// xylem:job xylem:math.max_value
// xylem:function max_value_cpp

extern "C" int max_value_cpp(int left, int right) {
    if (left > right) {
        return left;
    }
    return right;
}

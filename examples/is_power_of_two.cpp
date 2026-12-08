// xylem:job xylem:math.is_power_of_two
// xylem:function is_power_of_two_cpp
// xylem:signature int(int)
// xylem:returns optional_bool

extern "C" int is_power_of_two_cpp(int n) {
    return (n > 0 && (n & (n - 1)) == 0) ? 1 : 0;
}

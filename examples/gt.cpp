// xylem:job xylem:math.gt
// xylem:function gt_cpp
// xylem:signature int(double, double)
// xylem:returns optional_bool

extern "C" int gt_cpp(double x, double y) {
    return x > y ? 1 : 0;
}

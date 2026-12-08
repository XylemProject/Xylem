// xylem:job xylem:math.approx_equal
// xylem:function approx_equal_java
// xylem:returns optional_bool

public class ApproxEqual {
    public static int approx_equal_java(double x, double y, double eps) {
        if (!Double.isFinite(x) || !Double.isFinite(y) || !Double.isFinite(eps) || eps < 0.0) {
            return -1;
        }
        if (Math.abs(x - y) <= eps) { return 1; }
        return 0;
    }
}

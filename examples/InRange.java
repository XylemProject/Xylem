// xylem:job xylem:math.in_range
// xylem:function in_range_java
// xylem:returns optional_bool

public class InRange {
    public static int in_range_java(double x, double low, double high) {
        return (low <= x && x <= high) ? 1 : 0;
    }
}

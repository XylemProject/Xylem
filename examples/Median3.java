// xylem:job xylem:math.median3
// xylem:function median3_java

public class Median3 {
    public static double median3_java(double x, double y, double z) {
        double t;
        if (x > y) { t = x; x = y; y = t; }
        if (y > z) { t = y; y = z; z = t; }
        if (x > y) { t = x; x = y; y = t; }
        return y;
    }
}

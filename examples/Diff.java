// xylem:job xylem:math.diff
// xylem:function diff_java

public class Diff {
    public static double diff_java(double x, double y) {
        if (x >= y) {
            return x - y;
        }
        return y - x;
    }
}

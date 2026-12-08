// xylem:job xylem:math.min3
// xylem:function min3_java

public class Min3 {
    public static double min3_java(double x, double y, double z) {
        double m = (x <= y) ? x : y;
        return (m <= z) ? m : z;
    }
}

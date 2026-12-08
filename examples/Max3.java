// xylem:job xylem:math.max3
// xylem:function max3_java

public class Max3 {
    public static double max3_java(double x, double y, double z) {
        double m = (x >= y) ? x : y;
        return (m >= z) ? m : z;
    }
}

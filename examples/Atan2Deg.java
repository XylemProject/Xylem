// xylem:job xylem:math.atan2_deg
// xylem:function atan2_deg_java

public class Atan2Deg {
    public static double atan2_deg_java(double y, double x) {
        double r = Math.atan2(y, x) * (180.0 / Math.acos(-1.0));
        if (r <= -180.0) { r += 360.0; }
        return r;
    }
}

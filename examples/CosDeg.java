// xylem:job xylem:math.cos_deg
// xylem:function cos_deg_java

public class CosDeg {
    public static double cos_deg_java(double d) {
        return Math.cos(d * (Math.acos(-1.0) / 180.0));
    }
}

// xylem:job xylem:math.degrees
// xylem:function degrees_java

public class Degrees {
    public static double degrees_java(double r) {
        return r * (180.0 / Math.acos(-1.0));
    }
}

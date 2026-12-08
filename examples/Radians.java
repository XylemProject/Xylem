// xylem:job xylem:math.radians
// xylem:function radians_java

public class Radians {
    public static double radians_java(double d) {
        return d * (Math.acos(-1.0) / 180.0);
    }
}

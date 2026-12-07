// xylem:job xylem:math.lerp
// xylem:function lerp_java

public class Lerp {
    public static double lerp_java(double start, double end, double t) {
        return start + (end - start) * t;
    }
}

// xylem:job xylem:math.hermite
// xylem:function hermite_java

public class Hermite {
    public static double hermite_java(double t) {
        return t * t * (3.0 - 2.0 * t);
    }
}

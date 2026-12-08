// xylem:job xylem:math.fade
// xylem:function fade_java

public class Fade {
    public static double fade_java(double t) {
        return t * t * t * (t * (t * 6.0 - 15.0) + 10.0);
    }
}

// xylem:job xylem:math.mod
// xylem:function mod_java

public class Mod {
    private static double fmod(double a, double b) {
        return a % b;
    }

    public static double mod_java(double x, double y) {
        double r = fmod(x, y);
        if ((r < 0.0 && y > 0.0) || (r > 0.0 && y < 0.0)) {
            r += y;
        }
        return r;
    }
}

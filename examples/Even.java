// xylem:job xylem:math.even
// xylem:function even_java

public class Even {
    private static double fmod(double a, double b) {
        return a % b;
    }

    public static boolean even_java(double x) {
        double r = fmod(x, 2.0);
        if (r < 0.0) {
            r += 2.0;
        }
        return (r == 0.0);
    }
}

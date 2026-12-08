// xylem:job xylem:math.chebyshev
// xylem:function chebyshev_java

public class Chebyshev {
    public static double chebyshev_java(double x1, double y1, double x2, double y2) {
        double dx = Math.abs(x2 - x1);
        double dy = Math.abs(y2 - y1);
        return dx > dy ? dx : dy;
    }
}

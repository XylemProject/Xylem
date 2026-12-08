// xylem:job xylem:math.snap
// xylem:function snap_java

public class Snap {
    public static double snap_java(double x, double step) {
        return Math.floor((x + step / 2.0) / step) * step;
    }
}

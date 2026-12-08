// xylem:job xylem:math.floor_to
// xylem:function floor_to_java

public class FloorTo {
    public static double floor_to_java(double x, double step) {
        return Math.floor(x / step) * step;
    }
}

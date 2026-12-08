// xylem:job xylem:math.ceil_to
// xylem:function ceil_to_java

public class CeilTo {
    public static double ceil_to_java(double x, double step) {
        return Math.floor((x + step - 1.0) / step) * step;
    }
}

// xylem:job xylem:math.quantize
// xylem:function quantize_java

public class Quantize {
    public static double quantize_java(double x, double step) {
        return Math.floor(x / step) * step;
    }
}

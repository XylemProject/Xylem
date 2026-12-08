// xylem:job xylem:math.wrap_value
// xylem:function wrap_value_java

public class WrapValue {
    private static double fmod(double a, double b) {
        return a % b;
    }

    public static double wrap_value_java(double value, double low, double high) {
        double span = high - low;
        if (span == 0.0) {
            return low;
        }
        double offset = value - low;
        double r = fmod(offset, span);
        if ((r < 0.0 && span > 0.0) || (r > 0.0 && span < 0.0)) {
            r += span;
        }
        return low + r;
    }
}

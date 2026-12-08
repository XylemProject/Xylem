// xylem:job xylem:math.log
// xylem:function log_java

public class Log {
    public static double log_java(double x) {
        if (x <= 0.0) {
            return Double.NaN;
        }
        return Math.log(x);
    }
}

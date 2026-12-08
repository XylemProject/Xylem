// xylem:job xylem:math.round_to
// xylem:function round_to_java

public class RoundTo {
    public static double round_to_java(double x, double step) {
        return Math.floor((x + step / 2.0) / step) * step;
    }
}

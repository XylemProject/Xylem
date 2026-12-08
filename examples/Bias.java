// xylem:job xylem:math.bias
// xylem:function bias_java

public class Bias {
    public static double bias_java(double x, double bias) {
        return Math.pow(x, Math.log(bias) / Math.log(0.5));
    }
}

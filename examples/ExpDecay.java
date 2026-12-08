// xylem:job xylem:math.exp_decay
// xylem:function exp_decay_java

public class ExpDecay {
    public static double exp_decay_java(double value, double rate, double t) {
        return value * Math.exp(-rate * t);
    }
}

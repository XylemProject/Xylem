// xylem:job xylem:math.damp
// xylem:function damp_java

public class Damp {
    public static double damp_java(double current, double target, double rate, double dt) {
        return current + (target - current) * (1.0 - Math.exp(-rate * dt));
    }
}

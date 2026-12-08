// xylem:job xylem:math.pow_safe
// xylem:function pow_safe_java

public class PowSafe {
    public static double pow_safe_java(double base, double exponent) {
        if (base < 0.0 && exponent != Math.floor(exponent)) {
            return 0.0;
        }
        return Math.pow(base, exponent);
    }
}

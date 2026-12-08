// xylem:job xylem:math.noise1_safe
// xylem:function noise1_safe_java

public class Noise1Safe {
    private static double lattice(long ii) {
        return (double) ((ii * 1103515245L + 12345L) & 0x7FFFFFFFL) / (double) 0x7FFFFFFF;
    }

    public static double noise1_safe_java(double x) {
        if (!Double.isFinite(x)) { return Double.NaN; }
        double i = Math.floor(x);
        double f = x - i;
        long ii = (long) (i % 2147483648.0);
        double a = lattice(ii);
        double b = lattice(ii + 1L);
        double u = f * f * (3.0 - 2.0 * f);
        return a + (b - a) * u;
    }
}

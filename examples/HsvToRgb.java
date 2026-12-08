// xylem:job xylem:render.hsv_to_rgb
// xylem:function hsv_to_rgb_java

public class HsvToRgb {
    record Rgb(double r, double g, double b) {}

    // Python float `a % b` (floor-mod: result takes the sign of b), not C fmod.
    static double pyMod(double a, double b) {
        double r = a % b;
        if (r != 0 && ((r < 0) != (b < 0))) {
            r += b;
        }
        return r;
    }

    public static Rgb hsv_to_rgb_java(double h, double s, double v) {
        if (s == 0) {
            return new Rgb(v, v, v);
        }
        h = pyMod(h, 1.0) * 6.0;
        double i = Math.floor(h);
        double f = h - i;
        double p = v * (1.0 - s);
        double q = v * (1.0 - s * f);
        double t = v * (1.0 - s * (1.0 - f));
        if (i == 0) {
            return new Rgb(v, t, p);
        }
        if (i == 1) {
            return new Rgb(q, v, p);
        }
        if (i == 2) {
            return new Rgb(p, v, t);
        }
        if (i == 3) {
            return new Rgb(p, q, v);
        }
        if (i == 4) {
            return new Rgb(t, p, v);
        }
        return new Rgb(v, p, q);
    }
}

// xylem:job xylem:render.lerp_color_rgb
// xylem:function lerp_color_rgb_java

public class LerpColorRgb {
    record Rgb(double r, double g, double b) {}

    public static Rgb lerp_color_rgb_java(double r1, double g1, double b1, double r2, double g2, double b2, double t) {
        return new Rgb(r1 + (r2 - r1) * t, g1 + (g2 - g1) * t, b1 + (b2 - b1) * t);
    }
}

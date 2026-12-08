// xylem:job xylem:render.lerp_color_rgb
// xylem:function lerp_color_rgb_cs

public static class Xylem
{
    public static (double, double, double) lerp_color_rgb_cs(double r1, double g1, double b1, double r2, double g2, double b2, double t)
    {
        return (r1 + (r2 - r1) * t, g1 + (g2 - g1) * t, b1 + (b2 - b1) * t);
    }
}

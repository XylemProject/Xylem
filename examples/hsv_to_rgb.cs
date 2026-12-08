// xylem:job xylem:render.hsv_to_rgb
// xylem:function hsv_to_rgb_cs

public static class Xylem
{
    // Python float `a % b` (floor-mod: result takes the sign of b), not C# truncating %.
    static double PyMod(double a, double b)
    {
        double r = a % b;
        if (r != 0 && ((r < 0) != (b < 0)))
        {
            r += b;
        }
        return r;
    }

    public static (double, double, double) hsv_to_rgb_cs(double h, double s, double v)
    {
        if (s == 0)
        {
            return (v, v, v);
        }
        h = PyMod(h, 1.0) * 6.0;
        double i = System.Math.Floor(h);
        double f = h - i;
        double p = v * (1.0 - s);
        double q = v * (1.0 - s * f);
        double t = v * (1.0 - s * (1.0 - f));
        if (i == 0)
        {
            return (v, t, p);
        }
        if (i == 1)
        {
            return (q, v, p);
        }
        if (i == 2)
        {
            return (p, v, t);
        }
        if (i == 3)
        {
            return (p, q, v);
        }
        if (i == 4)
        {
            return (t, p, v);
        }
        return (v, p, q);
    }
}

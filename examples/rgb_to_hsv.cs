// xylem:job xylem:render.rgb_to_hsv
// xylem:function rgb_to_hsv_cs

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

    public static (double, double, double) rgb_to_hsv_cs(double r, double g, double b)
    {
        // Python max(r, g, b) / min(r, g, b): first item, replaced only by a strictly larger / smaller one.
        double high = r;
        if (g > high)
        {
            high = g;
        }
        if (b > high)
        {
            high = b;
        }
        double low = r;
        if (g < low)
        {
            low = g;
        }
        if (b < low)
        {
            low = b;
        }
        if (high == low)
        {
            return (0.0, 0.0, high);
        }
        double d = high - low;
        double s = d / high;
        double h;
        if (high == r)
        {
            h = PyMod((g - b) / d, 6.0);
        }
        else if (high == g)
        {
            h = (b - r) / d + 2.0;
        }
        else
        {
            h = (r - g) / d + 4.0;
        }
        return (h / 6.0, s, high);
    }
}

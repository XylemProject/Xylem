// xylem:job xylem:math.normalize_2d
// xylem:function normalize_2d_cs

public static class Xylem
{
    public static (double, double) normalize_2d_cs(double x, double y)
    {
        double length = System.Math.Sqrt(x * x + y * y);
        if (length == 0)
        {
            return (0.0, 0.0);
        }
        return (x / length, y / length);
    }
}

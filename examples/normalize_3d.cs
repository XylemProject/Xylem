// xylem:job xylem:math.normalize_3d
// xylem:function normalize_3d_cs

public static class Xylem
{
    public static (double, double, double) normalize_3d_cs(double x, double y, double z)
    {
        double length = System.Math.Sqrt(x * x + y * y + z * z);
        if (length == 0)
        {
            return (0.0, 0.0, 0.0);
        }
        return (x / length, y / length, z / length);
    }
}

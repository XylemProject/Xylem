// xylem:job xylem:math.angle_between_2d
// xylem:function angle_between_2d_cs

public static class Xylem
{
    public static double angle_between_2d_cs(double x1, double y1, double x2, double y2)
    {
        return System.Math.Atan2(System.Math.Abs(x1 * y2 - y1 * x2), x1 * x2 + y1 * y2);
    }
}

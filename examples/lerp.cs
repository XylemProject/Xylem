// xylem:job xylem:math.lerp
// xylem:function lerp_cs

public static class Xylem
{
    public static double lerp_cs(double start, double end, double t)
    {
        return start + (end - start) * t;
    }
}

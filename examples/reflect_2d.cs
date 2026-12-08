// xylem:job xylem:math.reflect_2d
// xylem:function reflect_2d_cs

public static class Xylem
{
    public static (double, double) reflect_2d_cs(double vx, double vy, double nx, double ny)
    {
        double d = vx * nx + vy * ny;
        return (vx - 2 * d * nx, vy - 2 * d * ny);
    }
}

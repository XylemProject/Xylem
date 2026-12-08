// xylem:job xylem:math.project_2d
// xylem:function project_2d_cs

public static class Xylem
{
    public static (double, double) project_2d_cs(double vx, double vy, double ox, double oy)
    {
        double denom = ox * ox + oy * oy;
        if (denom == 0)
        {
            return (0.0, 0.0);
        }
        double scale = (vx * ox + vy * oy) / denom;
        return (scale * ox, scale * oy);
    }
}

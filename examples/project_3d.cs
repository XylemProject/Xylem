// xylem:job xylem:math.project_3d
// xylem:function project_3d_cs

public static class Xylem
{
    public static (double, double, double) project_3d_cs(double vx, double vy, double vz, double ox, double oy, double oz)
    {
        double denom = ox * ox + oy * oy + oz * oz;
        if (denom == 0)
        {
            return (0.0, 0.0, 0.0);
        }
        double scale = (vx * ox + vy * oy + vz * oz) / denom;
        return (scale * ox, scale * oy, scale * oz);
    }
}

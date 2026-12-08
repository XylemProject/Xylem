// xylem:job xylem:math.reflect_3d
// xylem:function reflect_3d_cs

public static class Xylem
{
    public static (double, double, double) reflect_3d_cs(double vx, double vy, double vz, double nx, double ny, double nz)
    {
        double d = vx * nx + vy * ny + vz * nz;
        return (vx - 2 * d * nx, vy - 2 * d * ny, vz - 2 * d * nz);
    }
}

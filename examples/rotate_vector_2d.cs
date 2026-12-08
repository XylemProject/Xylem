// xylem:job xylem:math.rotate_vector_2d
// xylem:function rotate_vector_2d_cs

public static class Xylem
{
    public static (double, double) rotate_vector_2d_cs(double vx, double vy, double angle_radians)
    {
        double c = System.Math.Cos(angle_radians);
        double s = System.Math.Sin(angle_radians);
        return (vx * c - vy * s, vx * s + vy * c);
    }
}

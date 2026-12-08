// xylem:job xylem:physics.point_in_aabb
// xylem:function point_in_aabb_cs

public static class Xylem
{
    public static bool point_in_aabb_cs(double px, double py, double ax, double ay, double aw, double ah)
    {
        return ax <= px && px <= ax + aw && ay <= py && py <= ay + ah;
    }
}

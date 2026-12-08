// xylem:job xylem:physics.circle_aabb
// xylem:function circle_aabb_cs

public static class Xylem
{
    // Python's max(a, b) / min(a, b): keep a unless b is strictly greater / smaller.
    static double PyMax(double a, double b)
    {
        return b > a ? b : a;
    }

    static double PyMin(double a, double b)
    {
        return b < a ? b : a;
    }

    public static bool circle_aabb_cs(double cx, double cy, double cr, double ax, double ay, double aw, double ah)
    {
        double nearestX = PyMin(PyMax(cx, ax), ax + aw);
        double nearestY = PyMin(PyMax(cy, ay), ay + ah);
        double dx = cx - nearestX;
        double dy = cy - nearestY;
        return dx * dx + dy * dy <= cr * cr;
    }
}

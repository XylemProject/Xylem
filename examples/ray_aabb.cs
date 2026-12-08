// xylem:job xylem:physics.ray_aabb
// xylem:function ray_aabb_cs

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

    public static double ray_aabb_cs(double rx, double ry, double rdx, double rdy, double ax, double ay, double aw, double ah)
    {
        double tMin = 0.0;
        double tMax = double.PositiveInfinity;
        if (rdx == 0)
        {
            if (rx < ax || rx > ax + aw)
            {
                return -1.0;
            }
        }
        else
        {
            double t1 = (ax - rx) / rdx;
            double t2 = (ax + aw - rx) / rdx;
            if (t1 > t2)
            {
                double tmp = t1;
                t1 = t2;
                t2 = tmp;
            }
            tMin = PyMax(tMin, t1);
            tMax = PyMin(tMax, t2);
            if (tMin > tMax)
            {
                return -1.0;
            }
        }
        if (rdy == 0)
        {
            if (ry < ay || ry > ay + ah)
            {
                return -1.0;
            }
        }
        else
        {
            double t1 = (ay - ry) / rdy;
            double t2 = (ay + ah - ry) / rdy;
            if (t1 > t2)
            {
                double tmp = t1;
                t1 = t2;
                t2 = tmp;
            }
            tMin = PyMax(tMin, t1);
            tMax = PyMin(tMax, t2);
            if (tMin > tMax)
            {
                return -1.0;
            }
        }
        return tMin;
    }
}

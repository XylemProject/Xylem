// xylem:job xylem:math.look_direction_2d
// xylem:function look_direction_2d_cs

public static class Xylem
{
    public static double look_direction_2d_cs(double from_x, double from_y, double to_x, double to_y)
    {
        return System.Math.Atan2(to_y - from_y, to_x - from_x);
    }
}

// xylem:job xylem:util.clamp
// xylem:function clamp_cs

public static class Xylem
{
    public static int clamp_cs(int value, int minimum, int maximum)
    {
        if (value < minimum)
        {
            return minimum;
        }
        if (value > maximum)
        {
            return maximum;
        }
        return value;
    }
}

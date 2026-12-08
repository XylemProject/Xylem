// xylem:job xylem:math.is_power_of_two
// xylem:function is_power_of_two_cs

public static class Xylem
{
    public static bool is_power_of_two_cs(long n)
    {
        return n > 0 && (n & (n - 1)) == 0;
    }
}

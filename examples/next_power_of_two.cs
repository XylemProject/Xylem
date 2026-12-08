// xylem:job xylem:math.next_power_of_two
// xylem:function next_power_of_two_cs

public static class Xylem
{
    public static long next_power_of_two_cs(long n)
    {
        long p = 1;
        while (p < n)
        {
            p *= 2;
        }
        return p;
    }
}

// xylem:job xylem:math.is_power_of_two
// xylem:function is_power_of_two_java

public class IsPowerOfTwo {
    public static boolean is_power_of_two_java(long n) {
        return n > 0 && (n & (n - 1)) == 0;
    }
}

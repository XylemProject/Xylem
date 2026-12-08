// xylem:job xylem:math.min_value
// xylem:function min_value_java

public class MinValue {
    public static int min_value_java(int left, int right) {
        if (left < right) {
            return left;
        }
        return right;
    }
}

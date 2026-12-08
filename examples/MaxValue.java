// xylem:job xylem:math.max_value
// xylem:function max_value_java

public class MaxValue {
    public static int max_value_java(int left, int right) {
        if (left > right) {
            return left;
        }
        return right;
    }
}

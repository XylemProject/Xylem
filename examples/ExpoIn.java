// xylem:job xylem:math.expo_in
// xylem:function expo_in_java

public class ExpoIn {
    public static double expo_in_java(double t) {
        if (t == 0.0) {
            return 0.0;
        }
        return Math.pow(2.0, 10.0 * (t - 1.0));
    }
}

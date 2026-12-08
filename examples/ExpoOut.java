// xylem:job xylem:math.expo_out
// xylem:function expo_out_java

public class ExpoOut {
    public static double expo_out_java(double t) {
        if (t == 1.0) {
            return 1.0;
        }
        return 1.0 - Math.pow(2.0, -10.0 * t);
    }
}

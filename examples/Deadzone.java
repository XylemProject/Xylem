// xylem:job xylem:math.deadzone
// xylem:function deadzone_java

public class Deadzone {
    public static double deadzone_java(double value, double threshold) {
        if (threshold < 0.0) {
            threshold = -threshold;
        }
        if (value < 0.0) {
            if (-value <= threshold) {
                return 0.0;
            }
            return value;
        }
        if (value <= threshold) {
            return 0.0;
        }
        return value;
    }
}

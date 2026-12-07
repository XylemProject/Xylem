// xylem:job xylem:util.clamp
// xylem:function clamp_java

public class Clamp {
    public static int clamp_java(int value, int minimum, int maximum) {
        if (value < minimum) {
            return minimum;
        }
        if (value > maximum) {
            return maximum;
        }
        return value;
    }
}

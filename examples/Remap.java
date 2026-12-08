// xylem:job xylem:math.remap
// xylem:function remap_java

public class Remap {
    public static double remap_java(double x, double in_min, double in_max, double out_min, double out_max) {
        return (x - in_min) / (in_max - in_min) * (out_max - out_min) + out_min;
    }
}

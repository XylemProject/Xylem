// xylem:job xylem:math.look_direction_2d
// xylem:function look_direction_2d_java

public class LookDirection2d {
    public static double look_direction_2d_java(double from_x, double from_y, double to_x, double to_y) {
        return Math.atan2(to_y - from_y, to_x - from_x);
    }
}

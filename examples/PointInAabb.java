// xylem:job xylem:physics.point_in_aabb
// xylem:function point_in_aabb_java

public class PointInAabb {
    public static boolean point_in_aabb_java(double px, double py, double ax, double ay, double aw, double ah) {
        return ax <= px && px <= ax + aw && ay <= py && py <= ay + ah;
    }
}

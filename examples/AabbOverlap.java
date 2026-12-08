// xylem:job xylem:physics.aabb_overlap
// xylem:function aabb_overlap_java

public class AabbOverlap {
    public static boolean aabb_overlap_java(double ax, double ay, double aw, double ah, double bx, double by, double bw, double bh) {
        return (ax < bx + bw && ax + aw > bx && ay < by + bh && ay + ah > by);
    }
}

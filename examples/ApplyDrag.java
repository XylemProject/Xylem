// xylem:job xylem:physics.apply_drag
// xylem:function apply_drag_java

public class ApplyDrag {
    public static double apply_drag_java(double velocity, double drag, double dt) {
        return velocity * (1.0 - drag * dt);
    }
}

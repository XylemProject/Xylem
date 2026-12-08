// xylem:job xylem:physics.apply_gravity
// xylem:function apply_gravity_java

public class ApplyGravity {
    public static double apply_gravity_java(double velocity_y, double gravity, double dt) {
        return velocity_y + gravity * dt;
    }
}

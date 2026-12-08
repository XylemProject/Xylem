// xylem:job xylem:physics.spring_damper
// xylem:function spring_damper_java

public class SpringDamper {
    record SpringStep(double current, double velocity) {}

    public static SpringStep spring_damper_java(double current, double target, double velocity, double k, double damping, double dt) {
        double accel = k * (target - current) - damping * velocity;
        double newVelocity = velocity + accel * dt;
        double newCurrent = current + newVelocity * dt;
        return new SpringStep(newCurrent, newVelocity);
    }
}

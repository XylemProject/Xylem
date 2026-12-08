// xylem:job xylem:physics.spring_damp
// xylem:function spring_damp_java

public class SpringDamp {
    record SpringStep(double current, double velocity) {}

    public static SpringStep spring_damp_java(double current, double target, double velocity, double omega, double dt) {
        double x = omega * dt;
        double decay = 1.0 / (1.0 + x + 0.48 * x * x + 0.235 * x * x * x);
        double change = current - target;
        double temp = (velocity + omega * change) * dt;
        double newVelocity = (velocity - omega * temp) * decay;
        double newCurrent = target + (change + temp) * decay;
        return new SpringStep(newCurrent, newVelocity);
    }
}

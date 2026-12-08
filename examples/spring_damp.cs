// xylem:job xylem:physics.spring_damp
// xylem:function spring_damp_cs

public static class Xylem
{
    public static (double, double) spring_damp_cs(double current, double target, double velocity, double omega, double dt)
    {
        double x = omega * dt;
        double decay = 1.0 / (1.0 + x + 0.48 * x * x + 0.235 * x * x * x);
        double change = current - target;
        double temp = (velocity + omega * change) * dt;
        double newVelocity = (velocity - omega * temp) * decay;
        double newCurrent = target + (change + temp) * decay;
        return (newCurrent, newVelocity);
    }
}

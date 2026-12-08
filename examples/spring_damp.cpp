// xylem:job xylem:physics.spring_damp
// xylem:function spring_damp_cpp
// xylem:signature Spring(double, double, double, double, double)

struct Spring { double current; double velocity; };

extern "C" Spring spring_damp_cpp(double current, double target, double velocity, double omega, double dt) {
    double x = omega * dt;
    double decay = 1.0 / (1.0 + x + 0.48 * x * x + 0.235 * x * x * x);
    double change = current - target;
    double temp = (velocity + omega * change) * dt;
    double new_velocity = (velocity - omega * temp) * decay;
    double new_current = target + (change + temp) * decay;
    return Spring{new_current, new_velocity};
}

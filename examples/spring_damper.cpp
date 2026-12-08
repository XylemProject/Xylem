// xylem:job xylem:physics.spring_damper
// xylem:function spring_damper_cpp
// xylem:signature Spring(double, double, double, double, double, double)

struct Spring { double current; double velocity; };

extern "C" Spring spring_damper_cpp(double current, double target, double velocity, double k, double damping, double dt) {
    double accel = k * (target - current) - damping * velocity;
    double new_velocity = velocity + accel * dt;
    double new_current = current + new_velocity * dt;
    return Spring{new_current, new_velocity};
}

// xylem:job xylem:physics.apply_gravity
// xylem:function apply_gravity_cpp
// xylem:signature double(double, double, double)

extern "C" double apply_gravity_cpp(double velocity_y, double gravity, double dt) {
    return velocity_y + gravity * dt;
}

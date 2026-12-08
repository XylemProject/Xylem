// xylem:job xylem:physics.apply_drag
// xylem:function apply_drag_cpp
// xylem:signature double(double, double, double)

extern "C" double apply_drag_cpp(double velocity, double drag, double dt) {
    return velocity * (1.0 - drag * dt);
}

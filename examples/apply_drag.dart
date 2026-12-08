// xylem:job xylem:physics.apply_drag
// xylem:function apply_drag_dart

double apply_drag_dart(double velocity, double drag, double dt) => velocity * (1 - drag * dt);

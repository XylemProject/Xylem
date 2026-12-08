// xylem:job xylem:physics.apply_gravity
// xylem:function apply_gravity_dart

double apply_gravity_dart(double velocityY, double gravity, double dt) => velocityY + gravity * dt;

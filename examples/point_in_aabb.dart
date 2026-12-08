// xylem:job xylem:physics.point_in_aabb
// xylem:function point_in_aabb_dart

bool point_in_aabb_dart(double px, double py, double ax, double ay, double aw, double ah) {
  return ax <= px && px <= ax + aw && ay <= py && py <= ay + ah;
}

// xylem:job xylem:math.project_3d
// xylem:function project_3d_dart

(double, double, double) project_3d_dart(double vx, double vy, double vz, double ox, double oy, double oz) {
  final denom = ox * ox + oy * oy + oz * oz;
  if (denom == 0) {
    return (0.0, 0.0, 0.0);
  }
  final scale = (vx * ox + vy * oy + vz * oz) / denom;
  return (scale * ox, scale * oy, scale * oz);
}

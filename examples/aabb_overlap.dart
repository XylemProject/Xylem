// xylem:job xylem:physics.aabb_overlap
// xylem:function aabb_overlap_dart

bool aabb_overlap_dart(double ax, double ay, double aw, double ah, double bx, double by, double bw, double bh) => ax < bx + bw && ax + aw > bx && ay < by + bh && ay + ah > by;

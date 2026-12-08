// xylem:job xylem:physics.point_in_aabb
// xylem:function point_in_aabb_js

function point_in_aabb_js(px, py, ax, ay, aw, ah) {
  return ax <= px && px <= ax + aw && ay <= py && py <= ay + ah;
}

module.exports = { point_in_aabb_js };

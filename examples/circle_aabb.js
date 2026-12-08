// xylem:job xylem:physics.circle_aabb
// xylem:function circle_aabb_js

function circle_aabb_js(cx, cy, cr, ax, ay, aw, ah) {
  const nearest_x = Math.min(Math.max(cx, ax), ax + aw);
  const nearest_y = Math.min(Math.max(cy, ay), ay + ah);
  const dx = cx - nearest_x;
  const dy = cy - nearest_y;
  return dx * dx + dy * dy <= cr * cr;
}

module.exports = { circle_aabb_js };

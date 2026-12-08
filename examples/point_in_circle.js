// xylem:job xylem:physics.point_in_circle
// xylem:function point_in_circle_js

function point_in_circle_js(px, py, cx, cy, cr) {
  const dx = px - cx;
  const dy = py - cy;
  return dx * dx + dy * dy <= cr * cr;
}

module.exports = { point_in_circle_js };

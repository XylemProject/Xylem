// xylem:job xylem:physics.circle_circle
// xylem:function circle_circle_js

function circle_circle_js(c1x, c1y, r1, c2x, c2y, r2) {
  const dx = c2x - c1x;
  const dy = c2y - c1y;
  const reach = r1 + r2;
  return dx * dx + dy * dy <= reach * reach;
}

module.exports = { circle_circle_js };

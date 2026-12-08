// xylem:job xylem:math.dist
// xylem:function dist_js

function dist_js(x1, y1, x2, y2) {
  return Math.hypot(x2 - x1, y2 - y1);
}

module.exports = { dist_js };

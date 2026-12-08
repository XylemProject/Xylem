// xylem:job xylem:physics.aabb_overlap
// xylem:function aabb_overlap_js

function aabb_overlap_js(ax, ay, aw, ah, bx, by, bw, bh) {
  return ax < bx + bw && ax + aw > bx && ay < by + bh && ay + ah > by;
}

module.exports = { aabb_overlap_js };

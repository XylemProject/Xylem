-- xylem:job xylem:physics.aabb_overlap
-- xylem:function aabb_overlap_lua

function aabb_overlap_lua(ax, ay, aw, ah, bx, by, bw, bh)
  return ax < bx + bw and ax + aw > bx and ay < by + bh and ay + ah > by
end

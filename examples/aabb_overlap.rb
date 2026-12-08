# xylem:job xylem:physics.aabb_overlap
# xylem:function aabb_overlap_rb

def aabb_overlap_rb(ax, ay, aw, ah, bx, by, bw, bh)
  ax < bx + bw && ax + aw > bx && ay < by + bh && ay + ah > by
end

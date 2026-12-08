# xylem:job xylem:physics.aabb_overlap
# xylem:function aabb_overlap_nim

import std/math

proc aabb_overlap_nim*(ax, ay, aw, ah, bx, by, bw, bh: float): bool =
  ax < bx + bw and ax + aw > bx and ay < by + bh and ay + ah > by

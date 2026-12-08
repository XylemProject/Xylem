# xylem:job xylem:physics.point_in_aabb
# xylem:function point_in_aabb_ex

defmodule PointInAabbEx do
  def point_in_aabb_ex(px, py, ax, ay, aw, ah),
    do: ax <= px and px <= ax + aw and ay <= py and py <= ay + ah
end

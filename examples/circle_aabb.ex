# xylem:job xylem:physics.circle_aabb
# xylem:function circle_aabb_ex

defmodule CircleAabbEx do
  def circle_aabb_ex(cx, cy, cr, ax, ay, aw, ah) do
    nearest_x = min(max(cx, ax), ax + aw)
    nearest_y = min(max(cy, ay), ay + ah)
    dx = cx - nearest_x
    dy = cy - nearest_y
    dx * dx + dy * dy <= cr * cr
  end
end

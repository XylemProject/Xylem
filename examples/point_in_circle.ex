# xylem:job xylem:physics.point_in_circle
# xylem:function point_in_circle_ex

defmodule PointInCircleEx do
  def point_in_circle_ex(px, py, cx, cy, cr) do
    dx = px - cx
    dy = py - cy
    dx * dx + dy * dy <= cr * cr
  end
end

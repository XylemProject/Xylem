# xylem:job xylem:math.look_direction_2d
# xylem:function look_direction_2d_ex

defmodule LookDirection2dEx do
  def look_direction_2d_ex(from_x, from_y, to_x, to_y),
    do: :math.atan2(to_y - from_y, to_x - from_x)
end

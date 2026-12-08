# xylem:job xylem:math.angle_between_2d
# xylem:function angle_between_2d_ex

defmodule AngleBetween2dEx do
  def angle_between_2d_ex(x1, y1, x2, y2),
    do: :math.atan2(abs(x1 * y2 - y1 * x2), x1 * x2 + y1 * y2)
end

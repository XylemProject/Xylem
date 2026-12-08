# xylem:job xylem:math.rotate_vector_2d
# xylem:function rotate_vector_2d_ex

defmodule RotateVector2dEx do
  def rotate_vector_2d_ex(vx, vy, angle_radians) do
    c = :math.cos(angle_radians)
    s = :math.sin(angle_radians)
    {vx * c - vy * s, vx * s + vy * c}
  end
end

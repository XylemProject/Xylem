# xylem:job xylem:math.reflect_2d
# xylem:function reflect_2d_ex

defmodule Reflect2dEx do
  def reflect_2d_ex(vx, vy, nx, ny) do
    d = vx * nx + vy * ny
    {vx - 2 * d * nx, vy - 2 * d * ny}
  end
end

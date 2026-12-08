# xylem:job xylem:math.normalize_2d
# xylem:function normalize_2d_ex

defmodule Normalize2dEx do
  def normalize_2d_ex(x, y) do
    length = :math.sqrt(x * x + y * y)

    if length == 0 do
      {0.0, 0.0}
    else
      {x / length, y / length}
    end
  end
end

# xylem:job xylem:math.normalize_3d
# xylem:function normalize_3d_ex

defmodule Normalize3dEx do
  def normalize_3d_ex(x, y, z) do
    length = :math.sqrt(x * x + y * y + z * z)

    if length == 0 do
      {0.0, 0.0, 0.0}
    else
      {x / length, y / length, z / length}
    end
  end
end

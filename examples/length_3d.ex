# xylem:job xylem:math.length_3d
# xylem:function length_3d_ex

defmodule Length3dEx do
  def length_3d_ex(x, y, z), do: :math.sqrt(x * x + y * y + z * z)
end

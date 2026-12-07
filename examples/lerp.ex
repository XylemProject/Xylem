# xylem:job xylem:math.lerp
# xylem:function lerp_ex

defmodule LerpEx do
  def lerp_ex(start, stop, t), do: start + (stop - start) * t
end

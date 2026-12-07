# xylem:job xylem:math.smoothstep
# xylem:function smoothstep_ex

defmodule SmoothstepEx do
  def smoothstep_ex(edge0, edge1, x) do
    t = (x - edge0) / (edge1 - edge0)
    t = if t < 0, do: 0, else: t
    t = if t > 1, do: 1, else: t
    t * t * (3 - 2 * t)
  end
end

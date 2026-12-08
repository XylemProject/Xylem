# xylem:job xylem:physics.ray_aabb
# xylem:function ray_aabb_ex

defmodule RayAabbEx do
  # The BEAM has no float infinity. The atom :infinity stands in for Python's
  # math.inf as the initial t_max: in Erlang term order every number sorts
  # below every atom, so min(:infinity, t) is t and t > :infinity is false.
  def ray_aabb_ex(rx, ry, rdx, rdy, ax, ay, aw, ah) do
    case slab(rx, rdx, ax, aw, 0.0, :infinity) do
      :miss ->
        -1.0

      {t_min, t_max} ->
        case slab(ry, rdy, ay, ah, t_min, t_max) do
          :miss -> -1.0
          {t_min2, _t_max2} -> t_min2
        end
    end
  end

  defp slab(r, rd, a, size, t_min, t_max) do
    if rd == 0 do
      if r < a or r > a + size, do: :miss, else: {t_min, t_max}
    else
      t1 = (a - r) / rd
      t2 = (a + size - r) / rd
      {t1, t2} = if t1 > t2, do: {t2, t1}, else: {t1, t2}
      t_min = max(t_min, t1)
      t_max = min(t_max, t2)
      if t_min > t_max, do: :miss, else: {t_min, t_max}
    end
  end
end

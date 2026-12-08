# xylem:job xylem:physics.ray_circle
# xylem:function ray_circle_ex

defmodule RayCircleEx do
  def ray_circle_ex(rx, ry, rdx, rdy, cx, cy, cr) do
    fx = rx - cx
    fy = ry - cy
    c = fx * fx + fy * fy - cr * cr
    a = rdx * rdx + rdy * rdy

    cond do
      c <= 0 ->
        0.0

      a == 0 ->
        -1.0

      true ->
        b = fx * rdx + fy * rdy
        disc = b * b - a * c

        if disc < 0 do
          -1.0
        else
          t = (-b - :math.sqrt(disc)) / a
          if t < 0, do: -1.0, else: t
        end
    end
  end
end

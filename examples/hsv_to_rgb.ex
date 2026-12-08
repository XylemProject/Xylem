# xylem:job xylem:render.hsv_to_rgb
# xylem:function hsv_to_rgb_ex

defmodule HsvToRgbEx do
  def hsv_to_rgb_ex(h, s, v) do
    if s == 0 do
      {v, v, v}
    else
      h = py_float_mod(h, 1.0) * 6.0
      i = :math.floor(h)
      f = h - i
      p = v * (1.0 - s)
      q = v * (1.0 - s * f)
      t = v * (1.0 - s * (1.0 - f))

      cond do
        i == 0 -> {v, t, p}
        i == 1 -> {q, v, p}
        i == 2 -> {p, v, t}
        i == 3 -> {p, q, v}
        i == 4 -> {t, p, v}
        true -> {v, p, q}
      end
    end
  end

  # Python float `%`: C fmod, then shifted into the divisor's sign (floor-mod).
  defp py_float_mod(x, y) do
    m = :math.fmod(x, y)
    if m != 0 and (y < 0) != (m < 0), do: m + y, else: m
  end
end

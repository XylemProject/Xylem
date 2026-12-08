# xylem:job xylem:render.rgb_to_hsv
# xylem:function rgb_to_hsv_ex

defmodule RgbToHsvEx do
  def rgb_to_hsv_ex(r, g, b) do
    high = max(max(r, g), b)
    low = min(min(r, g), b)

    if high == low do
      {0.0, 0.0, high}
    else
      d = high - low
      s = d / high

      h =
        cond do
          high == r -> py_float_mod((g - b) / d, 6.0)
          high == g -> (b - r) / d + 2.0
          true -> (r - g) / d + 4.0
        end

      {h / 6.0, s, high}
    end
  end

  # Python float `%`: C fmod, then shifted into the divisor's sign (floor-mod).
  defp py_float_mod(x, y) do
    m = :math.fmod(x, y)
    if m != 0 and (y < 0) != (m < 0), do: m + y, else: m
  end
end

# xylem:job xylem:math.next_power_of_two
# xylem:function next_power_of_two_ex

defmodule NextPowerOfTwoEx do
  def next_power_of_two_ex(n), do: grow(1, n)

  defp grow(p, n) when p < n, do: grow(p * 2, n)
  defp grow(p, _n), do: p
end

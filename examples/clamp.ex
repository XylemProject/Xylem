# xylem:job xylem:util.clamp
# xylem:function clamp_ex

defmodule ClampEx do
  def clamp_ex(value, minimum, _maximum) when value < minimum, do: minimum
  def clamp_ex(value, _minimum, maximum) when value > maximum, do: maximum
  def clamp_ex(value, _minimum, _maximum), do: value
end

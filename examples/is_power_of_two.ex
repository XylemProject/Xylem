# xylem:job xylem:math.is_power_of_two
# xylem:function is_power_of_two_ex

defmodule IsPowerOfTwoEx do
  import Bitwise

  def is_power_of_two_ex(n), do: n > 0 and band(n, n - 1) == 0
end

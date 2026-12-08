# xylem:job xylem:math.is_power_of_two
# xylem:function is_power_of_two_nim

proc is_power_of_two_nim*(n: int): bool =
  n > 0 and (n and (n - 1)) == 0

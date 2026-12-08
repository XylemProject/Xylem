# xylem:job xylem:math.next_power_of_two
# xylem:function next_power_of_two_nim

proc next_power_of_two_nim*(n: int): int =
  var p = 1
  while p < n:
    p *= 2
  p

# xylem:job xylem:math.is_power_of_two
# xylem:function is_power_of_two_rb

def is_power_of_two_rb(n)
  n > 0 && (n & (n - 1)) == 0
end

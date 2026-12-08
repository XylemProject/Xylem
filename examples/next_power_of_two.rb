# xylem:job xylem:math.next_power_of_two
# xylem:function next_power_of_two_rb

def next_power_of_two_rb(n)
  p = 1
  p *= 2 while p < n
  p
end

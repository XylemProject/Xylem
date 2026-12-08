# xylem:job xylem:math.wrap_pi
# xylem:function wrap_pi_rb

def wrap_pi_rb(a)
  r = a % (2 * Math::PI)
  r -= 2 * Math::PI if r > Math::PI
  r
end

# xylem:job xylem:math.sign_or_zero
# xylem:function sign_or_zero_rb

def sign_or_zero_rb(x)
  return -1 if x < 0
  return 1 if x > 0
  0
end

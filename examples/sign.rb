# xylem:job xylem:math.sign
# xylem:function sign_rb

def sign_rb(value)
  return -1 if value < 0
  return 1 if value > 0
  0
end

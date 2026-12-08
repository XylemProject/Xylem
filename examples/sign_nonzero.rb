# xylem:job xylem:math.sign_nonzero
# xylem:function sign_nonzero_rb

def sign_nonzero_rb(x)
  (x > 0 ? 1 : 0) - (x < 0 ? 1 : 0)
end

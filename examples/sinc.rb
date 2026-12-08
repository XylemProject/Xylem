# xylem:job xylem:math.sinc
# xylem:function sinc_rb

def sinc_rb(x)
  return nil unless x.finite?
  return 1.0 if x == 0
  Math.sin(x) / x
end

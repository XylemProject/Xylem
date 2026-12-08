# xylem:job xylem:math.copysign
# xylem:function copysign_rb

def copysign_rb(x, y)
  return nil unless x.finite? && y.finite?
  return -x.abs if y < 0
  x.abs
end

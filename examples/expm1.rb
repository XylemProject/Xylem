# xylem:job xylem:math.expm1
# xylem:function expm1_rb

# math.expm1 (Ruby's Math has none): Kahan's accurate exp(x) - 1.
def xylem_expm1(x)
  x = x.to_f
  u = Math.exp(x)
  return x if u == 1.0
  um1 = u - 1.0
  return -1.0 if um1 == -1.0
  return um1 if u.infinite? || x.abs > 1.0
  um1 * x / Math.log(u)
end

def expm1_rb(x)
  return nil unless x.finite?
  xylem_expm1(x)
end

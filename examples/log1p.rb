# xylem:job xylem:math.log1p
# xylem:function log1p_rb

# math.log1p (Ruby's Math has none): Goldberg's accurate log(1 + x).
def xylem_log1p(x)
  x = x.to_f
  u = 1.0 + x
  return x if u == 1.0
  Math.log(u) * (x / (u - 1.0))
end

def log1p_rb(x)
  return nil if !x.finite? || x <= -1
  xylem_log1p(x)
end

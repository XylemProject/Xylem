# xylem:job xylem:math.fmod
# xylem:function fmod_rb

# C fmod on floats: remainder with the sign of x.
def xylem_fmod(x, y)
  r = x.abs % y.abs
  x < 0 || (x == 0 && (1.0 / x) < 0) ? -r : r
end

def fmod_rb(x, y)
  return nil if !(x.finite? && y.finite?) || y == 0
  xylem_fmod(x.to_f, y.to_f)
end

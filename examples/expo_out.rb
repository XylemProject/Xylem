# xylem:job xylem:math.expo_out
# xylem:function expo_out_rb

# Python **: Integer ** negative Integer gives a Float (Ruby would give a Rational).
def xylem_pow(a, b)
  if a.is_a?(Integer) && b.is_a?(Integer)
    return a**b if b >= 0
    return a.to_f**b
  end
  a.to_f**b.to_f
end

def expo_out_rb(t)
  t == 1 ? 1 : 1 - xylem_pow(2, -10 * t)
end

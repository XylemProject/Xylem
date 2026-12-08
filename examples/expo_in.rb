# xylem:job xylem:math.expo_in
# xylem:function expo_in_rb

# Python **: Integer ** negative Integer gives a Float (Ruby would give a Rational).
def xylem_pow(a, b)
  if a.is_a?(Integer) && b.is_a?(Integer)
    return a**b if b >= 0
    return a.to_f**b
  end
  a.to_f**b.to_f
end

def expo_in_rb(t)
  t == 0 ? 0 : xylem_pow(2, 10 * (t - 1))
end

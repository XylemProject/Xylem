# xylem:job xylem:math.expo_in_out
# xylem:function expo_in_out_rb

# Python **: Integer ** negative Integer gives a Float (Ruby would give a Rational).
def xylem_pow(a, b)
  if a.is_a?(Integer) && b.is_a?(Integer)
    return a**b if b >= 0
    return a.to_f**b
  end
  a.to_f**b.to_f
end

def expo_in_out_rb(t)
  return 0 if t == 0
  return 1 if t == 1
  return 0.5 * xylem_pow(2, 20 * t - 10) if t < 0.5
  1 - 0.5 * xylem_pow(2, -20 * t + 10)
end

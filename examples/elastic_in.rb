# xylem:job xylem:math.elastic_in
# xylem:function elastic_in_rb

# Python **: Integer ** negative Integer gives a Float (Ruby would give a Rational).
def xylem_pow(a, b)
  if a.is_a?(Integer) && b.is_a?(Integer)
    return a**b if b >= 0
    return a.to_f**b
  end
  a.to_f**b.to_f
end

def elastic_in_rb(t)
  return 0 if t == 0
  return 1 if t == 1
  -xylem_pow(2, 10 * t - 10) * xylem_pow(t * 10 - 10.75, 0.5)
end

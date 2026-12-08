# xylem:job xylem:math.bounce_in
# xylem:function bounce_in_rb

# Python **: Integer ** negative Integer gives a Float (Ruby would give a Rational).
def xylem_pow(a, b)
  if a.is_a?(Integer) && b.is_a?(Integer)
    return a**b if b >= 0
    return a.to_f**b
  end
  a.to_f**b.to_f
end

def bounce_in_rb(t)
  1 - bounce_out_rb(1 - t)
end

def bounce_out_rb(t)
  if t < 1 / 2.75
    7.5625 * t * t
  elsif t < 2 / 2.75
    7.5625 * xylem_pow(t - 1.5 / 2.75, 2) + 0.75
  elsif t < 2.5 / 2.75
    7.5625 * xylem_pow(t - 2.25 / 2.75, 2) + 0.9375
  else
    7.5625 * xylem_pow(t - 2.625 / 2.75, 2) + 0.984375
  end
end

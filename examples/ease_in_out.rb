# xylem:job xylem:math.ease_in_out
# xylem:function ease_in_out_rb

def ease_in_out_rb(t)
  t < 0.5 ? 2 * t * t : -1 + (4 - 2 * t) * t
end

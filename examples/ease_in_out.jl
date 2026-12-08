# xylem:job xylem:math.ease_in_out
# xylem:function ease_in_out_jl

ease_in_out_jl(t) = t < 0.5 ? 2 * t * t : -1 + (4 - 2 * t) * t

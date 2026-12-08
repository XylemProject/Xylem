# xylem:job xylem:math.back_out
# xylem:function back_out_jl

_pypow(a::Integer, b::Integer) = b < 0 ? float(a)^b : a^b
_pypow(a, b) = a^b
back_out_jl(t) = 1 + _pypow(t - 1, 2) * (2.70158 * (t - 1) + 1.70158)

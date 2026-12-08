# xylem:job xylem:math.cubic_out
# xylem:function cubic_out_jl

_pypow(a::Integer, b::Integer) = b < 0 ? float(a)^b : a^b
_pypow(a, b) = a^b
cubic_out_jl(t) = 1 - _pypow(1 - t, 3)

# xylem:job xylem:math.cubic_in_out
# xylem:function cubic_in_out_jl

_pypow(a::Integer, b::Integer) = b < 0 ? float(a)^b : a^b
_pypow(a, b) = a^b
cubic_in_out_jl(t) = t < 0.5 ? 4 * t * t * t : 1 - 4 * _pypow(1 - t, 3)

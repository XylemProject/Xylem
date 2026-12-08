# xylem:job xylem:math.expo_out
# xylem:function expo_out_jl

_pypow(a::Integer, b::Integer) = b < 0 ? float(a)^b : a^b
_pypow(a, b) = a^b
expo_out_jl(t) = t == 1 ? 1 : 1 - _pypow(2, -10 * t)

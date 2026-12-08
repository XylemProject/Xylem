# xylem:job xylem:math.expo_in_out
# xylem:function expo_in_out_jl

_pypow(a::Integer, b::Integer) = b < 0 ? float(a)^b : a^b
_pypow(a, b) = a^b
expo_in_out_jl(t) = t == 0 ? 0 : t == 1 ? 1 : t < 0.5 ? 0.5 * _pypow(2, 20 * t - 10) : 1 - 0.5 * _pypow(2, -20 * t + 10)

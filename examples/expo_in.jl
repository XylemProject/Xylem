# xylem:job xylem:math.expo_in
# xylem:function expo_in_jl

_pypow(a::Integer, b::Integer) = b < 0 ? float(a)^b : a^b
_pypow(a, b) = a^b
expo_in_jl(t) = t == 0 ? 0 : _pypow(2, 10 * (t - 1))

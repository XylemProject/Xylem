# xylem:job xylem:math.exp2
# xylem:function exp2_jl

_pypow(a::Integer, b::Integer) = b < 0 ? float(a)^b : a^b
_pypow(a, b) = a^b
exp2_jl(x) = _pypow(2, x)

# xylem:job xylem:math.exp10
# xylem:function exp10_jl

_pypow(a::Integer, b::Integer) = b < 0 ? float(a)^b : a^b
_pypow(a, b) = a^b
exp10_jl(x) = _pypow(10, x)

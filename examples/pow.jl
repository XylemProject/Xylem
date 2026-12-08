# xylem:job xylem:math.pow
# xylem:function pow_jl

_pypow(a::Integer, b::Integer) = b < 0 ? float(a)^b : a^b
_pypow(a, b) = a^b
pow_jl(x, y) = _pypow(x, y)

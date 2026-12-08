# xylem:job xylem:math.elastic_out
# xylem:function elastic_out_jl

_pypow(a::Integer, b::Integer) = b < 0 ? float(a)^b : a^b
_pypow(a, b) = a^b
elastic_out_jl(t) = t == 0 ? 0 : t == 1 ? 1 : _pypow(2, -10 * t) * (t * 10 - 0.75)^0.5 + 1

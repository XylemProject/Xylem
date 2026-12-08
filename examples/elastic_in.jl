# xylem:job xylem:math.elastic_in
# xylem:function elastic_in_jl

_pypow(a::Integer, b::Integer) = b < 0 ? float(a)^b : a^b
_pypow(a, b) = a^b
elastic_in_jl(t) = t == 0 ? 0 : t == 1 ? 1 : -(_pypow(2, 10 * t - 10)) * (t * 10 - 10.75)^0.5

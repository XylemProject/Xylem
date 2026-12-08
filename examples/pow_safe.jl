# xylem:job xylem:math.pow_safe
# xylem:function pow_safe_jl

_pypow(a::Integer, b::Integer) = b < 0 ? float(a)^b : a^b
_pypow(a, b) = a^b
function pow_safe_jl(base, exponent)
    if base < 0 && !isinteger(float(exponent))
        return 0.0
    end
    return _pypow(base, exponent)
end

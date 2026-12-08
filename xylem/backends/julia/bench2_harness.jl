# bench2 harness: Julia (Tier N, u64 bit sum). Protocol and policy: xylem/bench2/driver.py.
# julia --startup-file=no bench2_harness.jl <port.jl | @identity | @light | @heavy> <function> <arity>
# Not GC.@preserve (roots objects, does nothing against DCE): checksum written to a const Ref once per batch.

xylem_bench_identity(x) = x
xylem_bench_light(x) = x + 1.0
function xylem_bench_heavy(x)
    for _ in 1:64
        x = x * 1.0000001 + 0.5
    end
    return x
end

const XY_CK = Ref{UInt64}(0)
@noinline xy_opaque(x) = Base.inferencebarrier(x)::typeof(x)

@inline xy_fold(acc::UInt64, r::Float64) = acc + reinterpret(UInt64, r)
@inline xy_fold(acc::UInt64, r::Integer) = acc + reinterpret(UInt64, Int64(r))
@inline xy_fold(acc::UInt64, r::Bool) = acc + UInt64(r)
@inline xy_fold(acc::UInt64, r::Real) = acc + reinterpret(UInt64, Float64(r))
@inline xy_fold(acc::UInt64, r::Tuple) = foldl(xy_fold, r; init=acc)
@inline xy_fold(acc::UInt64, r::AbstractVector) = foldl(xy_fold, r; init=acc)

function xy_bench2(f::F, cases::Vector{T}, loops::Int) where {F,T<:Tuple}
    acc = UInt64(0)
    t0 = time_ns()
    for _ in 1:loops
        cs = xy_opaque(cases)                 # opaque args per pass
        @inbounds for c in eachindex(cs)
            acc = xy_fold(acc, f(cs[c]...))   # UInt64 + wraps
        end
    end
    t1 = time_ns()
    XY_CK[] = acc
    return (Int64(t1 - t0), acc)
end

xy_flat(r::Tuple) = collect(Float64, r)
xy_flat(r::AbstractVector) = collect(Float64, r)
xy_flat(r) = [Float64(r)]

function xy_serve(f, arity::Int)
    cases = NTuple{arity,Float64}[]
    while true
        line = readline(stdin)
        isempty(line) && eof(stdin) && return
        fs = split(line)
        isempty(fs) && continue
        try
            if fs[1] == "quit"
                return
            elseif fs[1] == "cases"
                n = parse(Int, fs[2])
                cases = NTuple{arity,Float64}[]
                for _ in 1:n
                    push!(cases, NTuple{arity,Float64}(parse.(Float64, split(readline(stdin)))))
                end
                println(stdout, "ok")
            elseif fs[1] == "call"
                v = xy_flat(f(cases[parse(Int, fs[2])+1]...))
                println(stdout, "ok ", length(v), " ", join((repr(x) for x in v), " "))
            elseif fs[1] == "bench2"
                ns, ck = xy_bench2(f, cases, parse(Int, fs[2]))
                println(stdout, "ok ", ns, " ", string(ck))
            else
                println(stdout, "err unknown request")
            end
        catch e
            println(stdout, "err ", replace(sprint(showerror, e), "\n" => " "))
        end
        flush(stdout)
    end
end

function xy_main()
    sel, name, arity = ARGS[1], ARGS[2], parse(Int, ARGS[3])
    if startswith(sel, "@")
        f = getfield(Main, Symbol("xylem_bench_", sel[2:end]))
    else
        Base.include(Main, sel)
        f = getfield(Main, Symbol(name))
    end
    Base.invokelatest(xy_serve, f, arity)   # newest world: sees the port's methods; specialises on typeof(f)
end

xy_main()

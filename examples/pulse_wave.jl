# xylem:job xylem:math.pulse_wave
# xylem:function pulse_wave_jl

function pulse_wave_jl(x, duty)
    if duty <= 0 || duty >= 1
        return nothing
    end
    return mod(x, 1) < duty ? 1 : 0
end

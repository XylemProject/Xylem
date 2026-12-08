// xylem:job xylem:math.saw_wave
// xylem:function saw_wave_zig

export fn saw_wave_zig(x: f64) f64 {
    return x - @floor(x);
}

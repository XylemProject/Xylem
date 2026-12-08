// xylem:job xylem:math.bounce_in
// xylem:function bounce_in_zig

fn bounce_out_from_in(t: f64) f64 {
    if (t < 1.0 / 2.75) {
        return 7.5625 * t * t;
    }
    if (t < 2.0 / 2.75) {
        const u: f64 = t - 1.5 / 2.75;
        return 7.5625 * u * u + 0.75;
    }
    if (t < 2.5 / 2.75) {
        const u: f64 = t - 2.25 / 2.75;
        return 7.5625 * u * u + 0.9375;
    }
    {
        const u: f64 = t - 2.625 / 2.75;
        return 7.5625 * u * u + 0.984375;
    }
}

export fn bounce_in_zig(t: f64) f64 {
    return 1.0 - bounce_out_from_in(1.0 - t);
}

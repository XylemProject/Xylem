# xylem:job xylem:math.bounce_in
# xylem:function bounce_in_pl

sub bounce_in_pl_bounce_out {
    my ($t) = @_;
    if ($t < 1 / 2.75) {
        return 7.5625 * $t * $t;
    }
    if ($t < 2 / 2.75) {
        return 7.5625 * ($t - 1.5 / 2.75) ** 2 + 0.75;
    }
    if ($t < 2.5 / 2.75) {
        return 7.5625 * ($t - 2.25 / 2.75) ** 2 + 0.9375;
    }
    return 7.5625 * ($t - 2.625 / 2.75) ** 2 + 0.984375;
}

sub bounce_in_pl {
    my ($t) = @_;
    return 1 - bounce_in_pl_bounce_out(1 - $t);
}

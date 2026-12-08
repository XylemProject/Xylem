# xylem:job xylem:math.damp_safe
# xylem:function damp_safe_pl

# math.isfinite: inf - inf and nan - nan are nan, never 0.
sub damp_safe_pl_isfinite {
    my $v = shift;
    return ($v - $v) == 0;
}

sub damp_safe_pl {
    my ($current, $target, $rate, $dt) = @_;
    if (!(damp_safe_pl_isfinite($current) && damp_safe_pl_isfinite($target) && damp_safe_pl_isfinite($rate) && damp_safe_pl_isfinite($dt))) {
        return undef;
    }
    if ($dt <= 0) {
        return undef;
    }
    return $current + ($target - $current) * (1 - exp(-$rate * $dt));
}

# xylem:job xylem:math.lerp_safe
# xylem:function lerp_safe_pl

# math.isfinite: inf - inf and nan - nan are nan, never 0.
sub lerp_safe_pl_isfinite {
    my $v = shift;
    return ($v - $v) == 0;
}

sub lerp_safe_pl {
    my ($start, $end, $t) = @_;
    if (!(lerp_safe_pl_isfinite($start) && lerp_safe_pl_isfinite($end) && lerp_safe_pl_isfinite($t))) {
        return undef;
    }
    return $start + ($end - $start) * $t;
}

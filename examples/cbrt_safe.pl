# xylem:job xylem:math.cbrt_safe
# xylem:function cbrt_safe_pl

# math.copysign: magnitude of x with the sign of y (sign of zero included).
sub cbrt_safe_pl_copysign {
    my ($x, $y) = @_;
    my $m = abs($x);
    return ($y < 0 || ($y == 0 && atan2($y, -1) < 0)) ? -$m : $m;
}

# math.isfinite: inf - inf and nan - nan are nan, never 0.
sub cbrt_safe_pl_isfinite {
    my $v = shift;
    return ($v - $v) == 0;
}

sub cbrt_safe_pl {
    my ($x) = @_;
    if (!(cbrt_safe_pl_isfinite($x))) {
        return undef;
    }
    return cbrt_safe_pl_copysign(abs($x) ** (1 / 3), $x);
}

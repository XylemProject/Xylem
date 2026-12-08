# xylem:job xylem:math.gain_safe
# xylem:function gain_safe_pl

# math.isfinite: inf - inf and nan - nan are nan, never 0.
sub gain_safe_pl_isfinite {
    my $v = shift;
    return ($v - $v) == 0;
}

sub gain_safe_pl {
    my ($x) = @_;
    if (!(gain_safe_pl_isfinite($x))) {
        return undef;
    }
    return $x < 0.5 ? 0.5 * (2 * $x) ** 0.5 : 1 - 0.5 * (2 * (1 - $x)) ** 0.5;
}

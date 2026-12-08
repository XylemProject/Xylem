# xylem:job xylem:math.exp10_safe
# xylem:function exp10_safe_pl

# math.isfinite: inf - inf and nan - nan are nan, never 0.
sub exp10_safe_pl_isfinite {
    my $v = shift;
    return ($v - $v) == 0;
}

sub exp10_safe_pl {
    my ($x) = @_;
    if (!(exp10_safe_pl_isfinite($x))) {
        return undef;
    }
    my $r = 10.0 ** $x;
    if (!exp10_safe_pl_isfinite($r)) {
        return undef;
    }
    return $r;
}

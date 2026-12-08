# xylem:job xylem:math.chebyshev_safe
# xylem:function chebyshev_safe_pl

# math.isfinite: inf - inf and nan - nan are nan, never 0.
sub chebyshev_safe_pl_isfinite {
    my $v = shift;
    return ($v - $v) == 0;
}

sub chebyshev_safe_pl {
    my ($x1, $y1, $x2, $y2) = @_;
    if (!defined($x1) || !defined($y1) || !defined($x2) || !defined($y2)) {
        return undef;
    }
    if (!(chebyshev_safe_pl_isfinite($x1) && chebyshev_safe_pl_isfinite($y1) && chebyshev_safe_pl_isfinite($x2) && chebyshev_safe_pl_isfinite($y2))) {
        return undef;
    }
    my $p = abs($x2 - $x1);
    my $q = abs($y2 - $y1);
    return $q > $p ? $q : $p;
}

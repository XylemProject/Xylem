# xylem:job xylem:math.approx_equal
# xylem:function approx_equal_pl

# math.isfinite: inf - inf and nan - nan are nan, never 0.
sub approx_equal_pl_isfinite {
    my $v = shift;
    return ($v - $v) == 0;
}

sub approx_equal_pl {
    my ($x, $y, $eps) = @_;
    if (!(approx_equal_pl_isfinite($x) && approx_equal_pl_isfinite($y) && approx_equal_pl_isfinite($eps)) || $eps < 0) {
        return undef;
    }
    return abs($x - $y) <= $eps;
}

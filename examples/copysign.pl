# xylem:job xylem:math.copysign
# xylem:function copysign_pl

# math.isfinite: inf - inf and nan - nan are nan, never 0.
sub copysign_pl_isfinite {
    my $v = shift;
    return ($v - $v) == 0;
}

sub copysign_pl {
    my ($x, $y) = @_;
    if (!(copysign_pl_isfinite($x) && copysign_pl_isfinite($y))) {
        return undef;
    }
    if ($y < 0) {
        return -abs($x);
    }
    return abs($x);
}

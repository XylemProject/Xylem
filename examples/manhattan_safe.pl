# xylem:job xylem:math.manhattan_safe
# xylem:function manhattan_safe_pl

# math.isfinite: inf - inf and nan - nan are nan, never 0.
sub manhattan_safe_pl_isfinite {
    my $v = shift;
    return ($v - $v) == 0;
}

sub manhattan_safe_pl {
    my ($x1, $y1, $x2, $y2) = @_;
    if (!defined($x1) || !defined($y1) || !defined($x2) || !defined($y2)) {
        return undef;
    }
    if (!(manhattan_safe_pl_isfinite($x1) && manhattan_safe_pl_isfinite($y1) && manhattan_safe_pl_isfinite($x2) && manhattan_safe_pl_isfinite($y2))) {
        return undef;
    }
    return abs($x2 - $x1) + abs($y2 - $y1);
}

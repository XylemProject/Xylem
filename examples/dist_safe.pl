# xylem:job xylem:math.dist_safe
# xylem:function dist_safe_pl

# math.hypot of two values.
sub dist_safe_pl_hypot {
    my ($p, $q) = @_;
    return sqrt($p * $p + $q * $q);
}

# math.isfinite: inf - inf and nan - nan are nan, never 0.
sub dist_safe_pl_isfinite {
    my $v = shift;
    return ($v - $v) == 0;
}

sub dist_safe_pl {
    my ($x1, $y1, $x2, $y2) = @_;
    if (!defined($x1) || !defined($y1) || !defined($x2) || !defined($y2)) {
        return undef;
    }
    if (!(dist_safe_pl_isfinite($x1) && dist_safe_pl_isfinite($y1) && dist_safe_pl_isfinite($x2) && dist_safe_pl_isfinite($y2))) {
        return undef;
    }
    return dist_safe_pl_hypot($x2 - $x1, $y2 - $y1);
}

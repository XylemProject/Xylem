# xylem:job xylem:math.log1p
# xylem:function log1p_pl

# math.isfinite: inf - inf and nan - nan are nan, never 0.
sub log1p_pl_isfinite {
    my $v = shift;
    return ($v - $v) == 0;
}

# math.log1p: Goldberg's accurate log(1 + x).
sub log1p_pl_log1p {
    my $x = shift;
    my $u = 1.0 + $x;
    return $x if $u == 1.0;
    return log($u) * ($x / ($u - 1.0));
}

sub log1p_pl {
    my ($x) = @_;
    if (!log1p_pl_isfinite($x) || $x <= -1) {
        return undef;
    }
    return log1p_pl_log1p($x);
}

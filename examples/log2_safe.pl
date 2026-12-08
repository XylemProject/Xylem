# xylem:job xylem:math.log2_safe
# xylem:function log2_safe_pl

# math.isfinite: inf - inf and nan - nan are nan, never 0.
sub log2_safe_pl_isfinite {
    my $v = shift;
    return ($v - $v) == 0;
}

# math.log2.
sub log2_safe_pl_log2 {
    return log($_[0]) / log(2);
}

sub log2_safe_pl {
    my ($x) = @_;
    if (!log2_safe_pl_isfinite($x) || $x <= 0) {
        return undef;
    }
    return log2_safe_pl_log2($x);
}

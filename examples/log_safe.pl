# xylem:job xylem:math.log_safe
# xylem:function log_safe_pl

# math.isfinite: inf - inf and nan - nan are nan, never 0.
sub log_safe_pl_isfinite {
    my $v = shift;
    return ($v - $v) == 0;
}

sub log_safe_pl {
    my ($x) = @_;
    if (!log_safe_pl_isfinite($x) || $x <= 0) {
        return undef;
    }
    return log($x);
}

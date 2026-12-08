# xylem:job xylem:math.saturate_safe
# xylem:function saturate_safe_pl

# math.isfinite: inf - inf and nan - nan are nan, never 0.
sub saturate_safe_pl_isfinite {
    my $v = shift;
    return ($v - $v) == 0;
}

sub saturate_safe_pl {
    my ($value) = @_;
    if (!(saturate_safe_pl_isfinite($value))) {
        return undef;
    }
    if ($value < 0) {
        return 0;
    }
    if ($value > 1) {
        return 1;
    }
    return $value;
}

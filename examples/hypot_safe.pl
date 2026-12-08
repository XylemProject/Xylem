# xylem:job xylem:math.hypot_safe
# xylem:function hypot_safe_pl

# math.hypot of two values.
sub hypot_safe_pl_hypot {
    my ($p, $q) = @_;
    return sqrt($p * $p + $q * $q);
}

# math.isfinite: inf - inf and nan - nan are nan, never 0.
sub hypot_safe_pl_isfinite {
    my $v = shift;
    return ($v - $v) == 0;
}

sub hypot_safe_pl {
    my ($a_, $b_) = @_;
    if (!defined($a_) || !defined($b_)) {
        return undef;
    }
    if (!(hypot_safe_pl_isfinite($a_) && hypot_safe_pl_isfinite($b_))) {
        return undef;
    }
    return hypot_safe_pl_hypot($a_, $b_);
}

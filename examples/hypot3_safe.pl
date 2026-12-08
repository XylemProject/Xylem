# xylem:job xylem:math.hypot3_safe
# xylem:function hypot3_safe_pl

# math.isfinite: inf - inf and nan - nan are nan, never 0.
sub hypot3_safe_pl_isfinite {
    my $v = shift;
    return ($v - $v) == 0;
}

sub hypot3_safe_pl {
    my ($a_, $b_, $c) = @_;
    if (!defined($a_) || !defined($b_) || !defined($c)) {
        return undef;
    }
    if (!(hypot3_safe_pl_isfinite($a_) && hypot3_safe_pl_isfinite($b_) && hypot3_safe_pl_isfinite($c))) {
        return undef;
    }
    return sqrt($a_ * $a_ + $b_ * $b_ + $c * $c);
}

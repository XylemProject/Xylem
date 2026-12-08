# xylem:job xylem:math.inverse_lerp_safe
# xylem:function inverse_lerp_safe_pl

# math.isfinite: inf - inf and nan - nan are nan, never 0.
sub inverse_lerp_safe_pl_isfinite {
    my $v = shift;
    return ($v - $v) == 0;
}

sub inverse_lerp_safe_pl {
    my ($a_, $b_, $x) = @_;
    if (!(inverse_lerp_safe_pl_isfinite($a_) && inverse_lerp_safe_pl_isfinite($b_) && inverse_lerp_safe_pl_isfinite($x))) {
        return undef;
    }
    if ($a_ == $b_) {
        return undef;
    }
    return ($x - $a_) / ($b_ - $a_);
}

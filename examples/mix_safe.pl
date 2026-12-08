# xylem:job xylem:math.mix_safe
# xylem:function mix_safe_pl

# math.isfinite: inf - inf and nan - nan are nan, never 0.
sub mix_safe_pl_isfinite {
    my $v = shift;
    return ($v - $v) == 0;
}

sub mix_safe_pl {
    my ($a_, $b_, $t) = @_;
    if (!(mix_safe_pl_isfinite($a_) && mix_safe_pl_isfinite($b_) && mix_safe_pl_isfinite($t))) {
        return undef;
    }
    return $a_ + ($b_ - $a_) * $t;
}

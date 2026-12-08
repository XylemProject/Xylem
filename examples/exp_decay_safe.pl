# xylem:job xylem:math.exp_decay_safe
# xylem:function exp_decay_safe_pl

# math.isfinite: inf - inf and nan - nan are nan, never 0.
sub exp_decay_safe_pl_isfinite {
    my $v = shift;
    return ($v - $v) == 0;
}

sub exp_decay_safe_pl {
    my ($value, $rate, $t) = @_;
    if (!(exp_decay_safe_pl_isfinite($value) && exp_decay_safe_pl_isfinite($rate) && exp_decay_safe_pl_isfinite($t))) {
        return undef;
    }
    if ($t < 0) {
        return undef;
    }
    return $value * exp(-$rate * $t);
}

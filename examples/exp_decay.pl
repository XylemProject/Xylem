# xylem:job xylem:math.exp_decay
# xylem:function exp_decay_pl

sub exp_decay_pl {
    my ($value, $rate, $t) = @_;
    return $value * exp(-$rate * $t);
}

# xylem:job xylem:math.damp
# xylem:function damp_pl

sub damp_pl {
    my ($current, $target, $rate, $dt) = @_;
    return $current + ($target - $current) * (1 - exp(-$rate * $dt));
}

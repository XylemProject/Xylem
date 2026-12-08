# xylem:job xylem:math.gain
# xylem:function gain_pl

sub gain_pl {
    my ($x) = @_;
    return $x < 0.5 ? 0.5 * (2 * $x) ** 0.5 : 1 - 0.5 * (2 * (1 - $x)) ** 0.5;
}
